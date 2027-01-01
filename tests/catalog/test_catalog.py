"""Test the catalog, and that its check finds faults. The CALM CLI runs on every pattern. No model."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import check_catalog as tool  # noqa: E402

CLI = Path(__file__).parent / "node_modules/@finos/calm-cli/dist/index.js"
CONTROL = "controls/security/identity-access/sec-001.requirement.json"
PATTERN = "patterns/data/cache-aside.pattern.json"
STANDARD = "standards/architecture/ownership.standard.json"
DECORATOR = "decorators/compliance/control-review.decorator.json"
MODEL = "decorators/examples/cache-aside.architecture.json"
FLOW = "decorators/examples/cache-miss.flow.json"


def setUpModule():
    if not CLI.is_file():
        reason = "The CALM CLI is not installed. Run: npm ci --ignore-scripts --prefix tests/catalog"
        if os.environ.get("CI"):
            raise RuntimeError(reason)  # CI must never skip this
        raise unittest.SkipTest(reason)


class Untouched(unittest.TestCase):
    def test_the_catalog_passes(self):
        results = list(tool.Checker().run())
        self.assertEqual([(name, message) for name, passed, message in results if not passed], [])
        self.assertEqual(len(results), 7)

    def test_command_line(self):
        def run(*arguments):
            return subprocess.run([sys.executable, str(ROOT / "tools/check_catalog.py"), *arguments],
                                  capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(run().returncode, 0)
        missing = run(str(ROOT / "docs"))
        self.assertEqual(missing.returncode, 1)
        self.assertIn("ERROR No CALM schemas in", missing.stdout)


class Faults(unittest.TestCase):
    """One deliberate fault at a time. The named check has to find it."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.catalog = Path(folder.name, "catalog")
        shutil.copytree(tool.CATALOG, self.catalog)

    def change(self, path, change):
        data = json.loads((self.catalog / path).read_text(encoding="utf-8"))
        change(data)
        (self.catalog / path).write_text(json.dumps(data), encoding="utf-8")

    def assert_fault(self, check, words):
        found = {name: message for name, passed, message in tool.Checker(self.catalog).run() if not passed}
        self.assertIn(words, found.get(check, f"nothing found by {check}, only {found}"))

    def test_id_differs_from_the_file_name(self):
        self.change(STANDARD, lambda schema: schema.update({"$id": "other.standard.json"}))
        self.assert_fault("check_names", "Use the file name")

    def test_the_same_file_name_twice(self):
        shutil.copy(self.catalog / PATTERN, self.catalog / "patterns/structure")
        self.assert_fault("check_names", "exists twice")

    def test_gap_in_the_numbers(self):
        for path, title, prefix in ((PATTERN, "PAT-099 Cache-aside", "PAT"), (STANDARD, "STD-099 Ownership", "STD")):
            with self.subTest(prefix):
                self.change(path, lambda schema: schema.update(title=title))
                self.assert_fault("check_names", f"{prefix}: the IDs have a gap")
                shutil.copy(tool.CATALOG / path, self.catalog / path)

    def test_control_removed(self):
        (self.catalog / CONTROL).unlink()
        self.assert_fault("check_priorities", "SEC: the IDs have a gap")

    def test_control_in_the_wrong_group(self):
        shutil.move(self.catalog / CONTROL, self.catalog / "controls/performance/sec-001.requirement.json")
        self.assert_fault("check_priorities", "does not belong in performance/")

    def test_control_without_a_priority_and_with_two(self):
        for change in (lambda groups: groups["P1"].remove("SEC-001"), lambda groups: groups["P2"].append("SEC-001")):
            self.change("controls/priorities.json", change)
            self.assert_fault("check_priorities", "priorities.json and the controls differ")
            shutil.copy(tool.CATALOG / "controls/priorities.json", self.catalog / "controls")

    def test_third_evidence_check(self):
        def add(schema):
            schema["properties"]["evidence"]["required"].append("third")
            schema["properties"]["evidence"]["properties"]["third"] = {"type": "string"}
        self.change(CONTROL, add)
        self.assert_fault("check_priorities", "exactly two evidence checks")

    def test_source_without_an_address(self):
        self.change(CONTROL, lambda schema: schema.update({"$comment": "NIST IA-2"}))
        self.assert_fault("check_priorities", "is not 'name: address'")

    def test_control_that_accepts_too_much(self):
        self.change(CONTROL, lambda schema: schema.update(additionalProperties=True))
        self.assert_fault("check_controls", "accepts an unknown field")

    def test_control_with_a_blank_owner(self):
        self.change(CONTROL, lambda schema: schema["properties"]["owner"].pop("pattern"))
        self.assert_fault("check_controls", "accepts a blank owner")

    def test_pattern_with_a_wrong_connection(self):
        def rename(schema):
            schema["properties"]["relationships"]["prefixItems"][0]["properties"]["unique-id"]["const"] = "a-to-b"
        self.change(PATTERN, rename)
        self.assert_fault("check_patterns", "does not match its endpoints")

    def test_pattern_that_accepts_an_extra_role(self):
        def loosen(schema):
            for key in ("maxItems", "items"):
                schema["properties"]["nodes"].pop(key, None)
        self.change(PATTERN, loosen)
        self.assert_fault("check_patterns", "accepts an extra role")

    def test_example_with_a_broken_control(self):
        def blank(model):
            for item in model["nodes"]:
                for control in item.get("controls", {}).values():
                    control["requirements"][0]["config"]["owner"] = " "
        self.change("decorators/examples/retrieval-augmented-generation.architecture.json", blank)
        self.assert_fault("check_examples", "not valid at owner")

    def test_flow_with_an_unknown_step(self):
        self.change(FLOW, lambda flow: flow["transitions"][0].update({"relationship-unique-id": "nowhere"}))
        self.assert_fault("check_examples", "unknown transition")

    def test_flow_with_another_architecture(self):
        self.change(FLOW, lambda flow: flow.update({"architecture-url": "other.architecture.json"}))
        self.assert_fault("check_examples", "an architecture that is not here")

    def test_standard_without_an_example(self):
        def remove(model):
            for item in model["nodes"]:
                item.pop("ownership", None)
        self.change(MODEL, remove)
        self.assert_fault("check_standards", "no example for ownership.standard.json")

    def test_standard_that_its_example_does_not_fit(self):
        self.change(STANDARD, lambda schema: schema["properties"]["ownership"]["required"].insert(0, "note"))
        self.assert_fault("check_standards", "not valid at ownership")

    def test_decorator_faults(self):
        for change, words in (
                (lambda item: item.update({"$schema": "../../standards/none.json"}), "is not here"),
                (lambda item: item.update({"applies-to": ["nowhere"]}), "or a part of it is not here"),
                (lambda item: item.update(target=["examples/none.json"]), "or a part of it is not here"),
                (lambda item: item["data"].update({"control-id": "SEC-999"}), "unknown control SEC-999"),
                (lambda item: item.update(type="other"), "not valid at type")):
            with self.subTest(words):
                self.change(DECORATOR, change)
                self.assert_fault("check_decorators", words)
                shutil.copy(tool.CATALOG / DECORATOR, self.catalog / DECORATOR)

    def test_decorator_removed(self):
        (self.catalog / DECORATOR).unlink()
        self.assert_fault("check_decorators", "no example for ['control-review.decorator.standard.json']")

    def test_file_that_is_not_json(self):
        (self.catalog / CONTROL).write_text("{", encoding="utf-8")
        self.assert_fault("check_names", "cannot be read as expected")


class CalmCli(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def calm(self, *arguments):
        return subprocess.run([shutil.which("node") or "node", str(CLI), *map(str, arguments)], cwd=tool.CATALOG,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")

    def passes(self, *arguments):
        result = self.calm(*arguments)
        return "" if result.returncode == 0 else f"calm {arguments[0]} {arguments[-1]}: {result.stdout}{result.stderr}"

    def test_every_pattern_makes_a_valid_architecture(self):
        patterns = sorted((tool.CATALOG / "patterns").glob("*/*.pattern.json"))
        examples = sorted((tool.CATALOG / "decorators/examples").glob("*.architecture.json"))
        self.assertTrue(patterns and examples)

        def pattern_works(pattern):
            model = self.folder / pattern.name.replace(".pattern.", ".architecture.")
            return (self.passes("validate", "--strict", "-p", pattern)
                    or self.passes("generate", "-p", pattern, "-o", model)
                    or self.passes("validate", "--strict", "-p", pattern, "-a", model))

        def example_works(example):
            name = example.name.replace(".architecture.", ".pattern.")
            pattern = next(path for path in patterns if path.name == name)
            return self.passes("validate", "--strict", "-p", pattern, "-a", example)

        with ThreadPoolExecutor(os.cpu_count() or 1) as pool:
            failed = [*pool.map(pattern_works, patterns), *pool.map(example_works, examples)]
        self.assertEqual([line for line in failed if line], [])

    def test_the_cli_rejects_a_missing_part(self):
        model = json.loads((tool.CATALOG / MODEL).read_text(encoding="utf-8"))
        model["nodes"].pop()
        broken = self.folder / "broken.architecture.json"
        broken.write_text(json.dumps(model), encoding="utf-8")
        self.assertNotEqual(self.calm("validate", "--strict", "-p", tool.CATALOG / PATTERN, "-a", broken).returncode, 0)


if __name__ == "__main__":
    unittest.main()
