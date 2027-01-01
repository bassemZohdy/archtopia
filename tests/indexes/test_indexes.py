"""Test that the indexes of the catalog are complete and up to date, and that the generator finds faults. No model."""

import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_indexes as tool  # noqa: E402

LINK = re.compile(r"\]\((?!https?:)([^)#]+)\)")
SCHEMAS = ("*.requirement.json", "*.pattern.json", "*.standard.json")


def run(arguments, catalog=tool.CATALOG):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = tool.main(arguments, catalog)
    return code, output.getvalue()


def identifier(schema):
    control = schema["properties"].get("control-id")
    return control["const"] if control else schema["title"].split()[0]


class Untouched(unittest.TestCase):
    def setUp(self):
        self.files = tool.build()
        self.schemas = {path: json.loads(path.read_text(encoding="utf-8"))
                        for pattern in SCHEMAS for path in tool.CATALOG.rglob(pattern)}

    def test_indexes_are_up_to_date(self):
        code, output = run(["--check"])
        self.assertEqual(code, 0, output)

    def test_every_entry_stands_once_in_the_main_index_and_once_in_its_group(self):
        groups = "\n".join(line for path, text in self.files.items() if path != "index.md"
                           for line in re.findall(r"^\| \[([A-Z]+-\d+)", text, re.M))
        for path, schema in self.schemas.items():
            with self.subTest(path.name):
                entry = re.escape(identifier(schema))
                self.assertEqual(len(re.findall(rf"(?:: |; |- ){entry} ", self.files["index.md"])), 1)
                self.assertEqual(len(re.findall(rf"^{entry}$", groups, re.M)), 1)

    def test_links_resolve_and_every_group_is_linked(self):
        for path, text in self.files.items():
            for link in LINK.findall(text):
                self.assertTrue((tool.CATALOG / path).parent.joinpath(link).is_file(), f"{path}: {link}")
        self.assertEqual(set(LINK.findall(self.files["index.md"])), set(self.files) - {"index.md"})

    def test_controls_without_a_source_are_marked(self):
        without = {identifier(schema) for path, schema in self.schemas.items()
                   if path.name.endswith(".requirement.json") and not schema.get("$comment")}
        rows = [line for path, text in self.files.items() if path.startswith("controls/")
                for line in text.splitlines() if line.startswith("| [")]
        marked = {re.match(r"\| \[([A-Z]+-\d+)", row)[1] for row in rows if row.endswith("| own rule |")}
        self.assertEqual(marked, without)
        self.assertEqual(len(marked), 42)
        self.assertTrue(all("](https://" in row for row in rows if not row.endswith("| own rule |")))

    def test_what_a_review_needs_stands_in_the_group(self):
        for path, schema in self.schemas.items():
            if path.name.endswith(".requirement.json"):
                row = next(line for line in self.files[(path.parent / "index.md").relative_to(tool.CATALOG).as_posix()]
                           .splitlines() if line.startswith(f"| [{identifier(schema)}]"))
                for check in schema["properties"]["evidence"]["properties"].values():
                    self.assertIn(check["description"], row)
                self.assertIn(schema["properties"]["description"]["const"], row)


class Faults(unittest.TestCase):
    """One deliberate fault at a time, on a copy."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.catalog = Path(folder.name, "catalog")
        shutil.copytree(tool.CATALOG, self.catalog)

    def change(self, path, change):
        data = json.loads((self.catalog / path).read_text(encoding="utf-8"))
        change(data)
        (self.catalog / path).write_text(json.dumps(data), encoding="utf-8")

    def assert_error(self, words, arguments=("--check",)):
        code, output = run(list(arguments), self.catalog)
        self.assertEqual(code, 1, output)
        self.assertIn(words, output)

    def test_index_edited_by_hand(self):
        file = self.catalog / "controls/performance/index.md"
        file.write_bytes(file.read_bytes() + b"x\n")
        self.assert_error("controls/performance/index.md: stale or missing")
        self.assertEqual(run([], self.catalog)[0], 0)
        self.assertEqual(run(["--check"], self.catalog)[0], 0)

    def test_schema_changed_without_a_new_index(self):
        self.change("controls/performance/perf-001.requirement.json",
                    lambda schema: schema["properties"]["name"].update(const="Another name"))
        self.assert_error("ERROR index.md: stale or missing")

    def test_index_removed_and_index_without_a_group(self):
        (self.catalog / "patterns/ai/index.md").unlink()
        self.assert_error("patterns/ai/index.md: stale or missing")
        (self.catalog / "decorators/examples/index.md").write_text("x\n", encoding="utf-8")
        self.assert_error("decorators/examples/index.md: no group belongs to it")

    def test_index_that_is_too_large(self):
        self.change("patterns/data/cqrs.pattern.json", lambda schema: schema.update(description="x" * 12_000))
        self.assert_error("ERROR index.md: ", ())
        self.assert_error("ERROR patterns/data/index.md: ", ())
        self.assert_error("it has to stay under 12000", ())

    def test_pattern_without_guidance_and_guidance_without_a_pattern(self):
        self.change("patterns/guidance.json", lambda data: data["patterns"].pop("PAT-014"))
        self.assert_error("has nothing for PAT-014")
        shutil.copy(tool.CATALOG / "patterns/guidance.json", self.catalog / "patterns")
        (self.catalog / "patterns/data/cache-aside.pattern.json").unlink()
        self.assert_error("entries without a pattern: ['PAT-014']")

    def test_guidance_with_an_unknown_control(self):
        self.change("patterns/guidance.json", lambda data: data["patterns"]["PAT-014"].update(controls=["ARC-099"]))
        self.assert_error("unknown controls for PAT-014: ['ARC-099']")

    def test_control_without_a_priority(self):
        self.change("controls/priorities.json", lambda data: data["P1"].remove("ARC-001"))
        self.assert_error("ERROR KeyError: 'ARC-001'")

    def test_unknown_group_of_controls(self):
        shutil.move(self.catalog / "controls/security/model-safety", self.catalog / "controls/security/models")
        self.assert_error("groups of controls and CONTROL_GROUPS differ")

    def test_standard_removed_and_decorator_without_an_example(self):
        (self.catalog / "decorators/security/risk-review.decorator.json").unlink()
        self.assert_error("no example decorator for DEC-009")
        (self.catalog / "standards/architecture/ownership.standard.json").unlink()
        self.assert_error("entries without a standard: ['STD-001']")

    def test_text_that_breaks_the_table(self):
        self.change("patterns/data/cqrs.pattern.json", lambda schema: schema.update(description="a | b"))
        self.assert_error("a table cell cannot hold 'a | b'")

    def test_unknown_argument(self):
        code, output = run(["--chek"], self.catalog)
        self.assertEqual(code, 1)
        self.assertIn("--check", output)


if __name__ == "__main__":
    unittest.main()
