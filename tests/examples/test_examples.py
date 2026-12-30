"""Check the examples: complete, every specialist covered, links resolve, and copied files unchanged. No model."""

import csv
import hashlib
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HEADINGS = ("## Ask", "## A good answer")
SKILLS = {"architecture-design", "architecture-review", "architecture-readiness"}
CONTROLS = {"architecture", "compliance", "operational", "performance"} | {  # the groups of the catalog
    f"security/{group}" for group in (
        "application-assurance", "availability-recovery", "capability-governance", "communications", "data-protection",
        "execution-safety", "identity-access", "knowledge-memory", "model-safety", "monitoring-response",
        "platform-protection", "release-assurance")}
STATES = {"finished", "half built", "barely started"}


def names_to_cover(root):
    """By kind: everything that at least one example has to name."""
    data = json.loads((root / "tests/evals/suites.json").read_text(encoding="utf-8"))
    specialists = {skill for skills in data["suites"].values() for skill in skills if skill.startswith("arch-")}
    return {"skill": SKILLS, "specialist": specialists, "group of controls": CONTROLS,
            "group of patterns": set(data["patterns"]), "stack": set(data["stacks"]), "state": STATES}


def read_names(text):
    """By kind: what the lines below the title of an example name."""
    lines = dict(re.findall(r"^- \*\*(\w+):\*\* (.+)$", text, re.M))
    catalog = dict(re.findall(r"(controls|patterns) ([^;]+)", lines.get("Catalog", "")))
    code = lines.get("Code", "")
    texts = {"skill": lines.get("Skill", lines.get("Skills", "")), "specialist": lines.get("Specialists", ""),
             "group of controls": catalog.get("controls", ""), "group of patterns": catalog.get("patterns", ""),
             "stack": code}
    names = {kind: set(re.findall(r"`([^`]+)`", part)) for kind, part in texts.items()}
    return {**names, "state": {code.split(", ")[-1]} if code else set()}


def find_problems(root):
    examples, known = root / "examples", names_to_cover(root)
    covered = {kind: set() for kind in known}
    index = (examples / "README.md").read_text(encoding="utf-8")
    pages = [examples / "README.md"]
    for folder in sorted(path for path in examples.iterdir() if path.is_dir()):
        page, files = folder / "README.md", [file for file in (folder / "input").rglob("*") if file.is_file()]
        if not page.is_file() or not files:
            yield f"{folder.name}: README.md or input files are missing"
            continue
        pages.append(page)
        text = page.read_text(encoding="utf-8")
        if f"]({folder.name}/README.md)" not in index:
            yield f"{folder.name}: not in the list of examples/README.md"
        for heading in HEADINGS:
            if not re.search(rf"^{heading}\b", text, re.M):
                yield f"{folder.name}: the part {heading!r} is missing"
        for kind, names in read_names(text).items():
            yield from (f"{folder.name}: {name} is no {kind}" for name in sorted(names - known[kind]))
            covered[kind] |= names
        for file in files:
            content = file.read_bytes()
            if b"\r" in content or not content.endswith(b"\n"):
                yield f"{folder.name}: {file.name} needs LF, also at its end"
            if re.search(rb"archtopia|arch-[a-z]{2}|good answer|planted", content, re.I):
                yield f"{folder.name}: {file.name} says that it belongs to an example"
            try:
                if file.suffix == ".json":
                    json.loads(content)
                if file.suffix == ".csv":
                    rows = list(csv.reader(content.decode("utf-8").splitlines()))
                    if len({len(row) for row in rows}) != 1:
                        raise ValueError("rows of different length")
            except ValueError as error:
                yield f"{folder.name}: {file.name} cannot be read: {error}"
        for name, wanted in re.findall(r"`input/(\S+)` is a copy\b.*SHA-256 `([0-9a-f]{64})`", text):
            if hashlib.sha256((folder / "input" / name).read_bytes()).hexdigest() != wanted:
                yield f"{folder.name}: {name} differs from its source"
    for kind in known:
        yield from (f"The {kind} {name} is in no example" for name in sorted(known[kind] - covered[kind]))
    for page in pages:
        for link in re.findall(r"\]\((?!https?:)([^)#]+)", page.read_text(encoding="utf-8")):
            if not (page.parent / link).exists():
                yield f"{page.parent.name}: the link {link} leads nowhere"


class Examples(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(list(find_problems(ROOT)), [])


class Faults(unittest.TestCase):
    """Each check has to fail on a deliberate fault."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copytree(ROOT / "examples", self.root / "examples")
        for path in ("tests/evals", "plugins/archtopia"):
            (self.root / path).mkdir(parents=True)
        for path in ("tests/evals/suites.json", "tests/evals/README.md", "plugins/archtopia/README.md"):
            shutil.copyfile(ROOT / path, self.root / path)
        self.assertEqual(list(find_problems(self.root)), [])

    def change(self, path, old, new):
        file = self.root / "examples" / path
        content = file.read_bytes()
        self.assertIn(old, content)
        file.write_bytes(content.replace(old, new))

    def expect(self, *problems):
        self.assertEqual([problem.split(" cannot be read")[0] for problem in find_problems(self.root)], list(problems))

    def test_missing_input(self):
        shutil.rmtree(self.root / "examples/online-shop/input")
        self.assertIn("online-shop: README.md or input files are missing", list(find_problems(self.root)))

    def test_not_in_the_list(self):
        self.change("README.md", b"(two-regions/README.md)", b"(safer-releases/README.md)")
        self.expect("two-regions: not in the list of examples/README.md")

    def test_missing_part(self):
        self.change("two-regions/README.md", b"## Ask", b"## Question")
        self.expect("two-regions: the part '## Ask' is missing")

    def test_unknown_and_uncovered_specialist(self):
        self.change("two-regions/README.md", b"`arch-cost`", b"`arch-money`")
        self.expect("two-regions: arch-money is no specialist", "The specialist arch-cost is in no example")

    def test_uncovered_groups_stack_and_state(self):
        self.change("knowledge-assistant/README.md", b"controls `security/knowledge-memory`, ", b"controls ")
        self.change("price-service/README.md", b"`data`, `structure`, ", b"`data`, ")
        self.change("price-service/README.md", b"- **Code:** `java`, finished\n", b"")
        self.expect("The group of controls security/knowledge-memory is in no example",
                    "The group of patterns structure is in no example", "The stack java is in no example",
                    "The state finished is in no example")

    def test_uncovered_skill(self):
        for name in ("clinic-booking", "garage-change"):
            self.change(f"{name}/README.md", b"`architecture-readiness`", b"`architecture-review`")
        self.expect("The skill architecture-readiness is in no example")

    def test_line_ends(self):
        self.change("online-shop/input/brief.md", b"\n", b"\r\n")
        self.expect("online-shop: brief.md needs LF, also at its end")

    def test_input_that_gives_itself_away(self):
        self.change("online-shop/input/brief.md", b"# Brief", b"# Archtopia brief")
        self.expect("online-shop: brief.md says that it belongs to an example")

    def test_broken_json_and_csv(self):
        self.change("nightly-to-live/input/sale.json", b"{", b"")
        self.change("safer-releases/input/releases.csv", b"41,", b"41,,")
        self.expect("nightly-to-live: sale.json", "safer-releases: releases.csv")

    def test_changed_copy(self):
        self.change("clinic-booking/input/clinic.architecture.json", b"AES-256", b"AES-128")
        self.expect("clinic-booking: clinic.architecture.json differs from its source")

    def test_broken_link(self):
        self.change("README.md", b"../tests/evals/README.md", b"../tests/cases/README.md")
        self.expect("examples: the link ../tests/cases/README.md leads nowhere")


if __name__ == "__main__":
    unittest.main()
