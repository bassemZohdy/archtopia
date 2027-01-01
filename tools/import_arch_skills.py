"""Copy the skills of arch-skills into the plugin with the changes that need no judgment, or compare them.

    git clone https://github.com/bassemZohdy/arch-skills
    python tools/import_arch_skills.py arch-skills            write the files
    python tools/import_arch_skills.py --check arch-skills    write nothing, and list every difference

Source: https://github.com/bassemZohdy/arch-skills, MIT license, at the commit below. The script reads that commit from
the history of the clone, so files changed in the clone do not matter. What it changes, and nothing else:

- Three skills get their new names, in their folders and in every text. 33 specialists move into architecture-design,
  and their SKILL.md becomes instructions.md. The front matter of the three SKILL.md files stays as it is here.
- Left out: passages marked needs-scripts, Python files, the link lists awesome-architecture.md with every line that
  names them, and the framework files that serve only the old scripts.
- "Outer package root" and package-catalog.json become fixed relative paths.
- Diagram templates get the ending .txt, also where a text names them.
- "Baseline revision/hash" becomes "baseline revision" in the templates.
- Package manager commands in three specialists get the wording of the edition in the Claude directory.

Each replacement has a fixed number of places. If one is not found, the script stops, so nothing is left out silently.
It is deleted after the last comparison with arch-skills. Needs Python 3.10 or later and Git. Exit code 0: fine.
1: differences, or a wrong source.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

COMMIT = "2a62d93229f574fdd73048b9bbdbee0334e1c658"
SKILLS = Path(__file__).resolve().parents[1] / "plugins/archtopia/skills"
NEW_NAMES = {
    "arch-orchestrator": "architecture-design",
    "arch-review": "architecture-review",
    "arch-evaluate": "architecture-readiness",
}
LIBRARY = "architecture-design"
FRAMEWORK = ("records.md", "contribution-contract.md", "project-schema.json", "config.example.json")
SPECIALISTS, TEMPLATES, REVISIONS, LINK_LISTS = 33, 11, 28, 32
TEMPLATE_ENDINGS = (".mmd", ".puml", ".drawio")

PASSAGE = re.compile(r"^<!-- needs-scripts:start -->\n.*?^<!-- needs-scripts:end -->\n\n?", re.S | re.M)
OLD_NAME = re.compile(r"(?<![\w-])(arch-orchestrator|arch-review|arch-evaluate)(?![\w-])")
TEMPLATE = re.compile(r"(-templates/[\w.-]+?\.(?:mmd|puml|drawio))(?!\.txt)")
LINK_LIST = re.compile(r"^- `references/awesome-architecture\.md`[^\n]*\n", re.M)

# The paragraph that 28 specialists share.
SHARED = ("`framework/contribution-contract.md` from the outer\n"
          "package root (the repository root in a source checkout). Keep standalone tasks\n",
          "`../../framework/contribution-contract.md`. Keep standalone tasks\n")
SHARED_PLACES = 28

# Old text -> new text, once each, by the path in arch-skills. Applied before the names change.
REPLACE = {
    "framework/contribution-contract.md": [
        ("The builder copies this canonical contract and schemas into every installed\n"
         "package. Resolve framework and shared `scripts/dap*.py` helpers from the outer package root, including\n"
         "when reading a bundled specialist. Resolve a specialist's references/assets from\n"
         "its resource_root in package-catalog.json; resolve skill-local helpers such as\n"
         "the decision math validator from that same resource root. Related skill names\n"
         "are optional handoffs, not recursive invocation requirements. If a selected\n"
         "expert installation lacks a specialist, use existing evidence or state the gap.\n",
         "This contract and the record schema are in `framework/` of the skill\n"
         "`architecture-design`. A specialist is in `specialists/<name>/` beside it. Its\n"
         "references/assets are in its own folder. Related skill names\n"
         "are optional handoffs, not recursive invocation requirements. If a\n"
         "specialist is missing, use existing evidence or state the gap.\n"),
    ],
    "framework/records.md": [
        ("For an authorized real-project migration, follow [schema-2 migration](schema-2-migration.md).\n", ""),
    ],
    "skills/arch-orchestrator/SKILL.md": [
        ("In a built package, resolve modules through\n   package-catalog.json. Record",
         "Read each one from\n   `specialists/<name>/instructions.md`. Record"),
        ("For requested external reading, load `references/awesome-architecture.md`;\n"
         "community links do not replace primary evidence for a design decision.\n\n", ""),
    ],
    "skills/arch-orchestrator/references/skill-catalog.md": [
        ("In a built public package, use package-catalog.json to locate instructions.md\n"
         "and its resource root; SKILL.md is the standalone expert/source entry.\n",
         "Each specialist is in `../specialists/<name>/`; start with its `instructions.md`.\n"),
        ("Resolve names through the built\npackage catalog, or report a missing optional specialist in a selected expert install.\n",
         "Report a specialist\nthat is missing.\n"),
    ],
    "skills/arch-orchestrator/references/workflow-modes.md": [
        ("In a built package, read package-catalog.json for module paths. Load only the\n"
         "selected module's instructions.md and relevant resources; paths inside that\n"
         "module resolve from its resource_root. Deterministic scripts and framework paths\n"
         "resolve from the outer installed package. Reading",
         "Each module is in `../specialists/<name>/`. Load only the\n"
         "selected module's instructions.md and relevant resources; paths inside that\n"
         "module resolve from its own folder. The framework is in `../framework/`. Reading"),
        ("Expert installations may instead load a selected standalone skill. Keep narrow\n", "Keep narrow\n"),
    ],
    "skills/arch-review/SKILL.md": [
        ("Resolve bundled specialists using the\nouter package's package-catalog.json; load only",
         "Read each specialist from\n`../architecture-design/specialists/<name>/instructions.md`; load only"),
        ("`framework/contribution-contract.md` from that package root\n",
         "`../architecture-design/framework/contribution-contract.md`\n"),
    ],
    "skills/arch-evaluate/SKILL.md": [
        ("Read `framework/records.md` for", "Read `../architecture-design/framework/records.md` for"),
    ],
    "skills/arch-evaluate/references/evaluation-contract.md": [
        ("Read the packaged framework/records.md and project-schema.json for",
         "Read `records.md` and `project-schema.json` in `../../architecture-design/framework/` for"),
    ],
    "skills/arch-decision/SKILL.md": [
        ("the packaged `framework/contribution-contract.md`", "`../../framework/contribution-contract.md`"),
        ("## Further Reading\n\n", ""),
    ],
    "skills/arch-diagrams/SKILL.md": [
        ("`framework/contribution-contract.md` from the outer\npackage root. Return",
         "`../../framework/contribution-contract.md`. Return"),
    ],
    "skills/arch-doc/SKILL.md": [
        ("and the packaged\n`framework/contribution-contract.md`", "and\n`../../framework/contribution-contract.md`"),
        ("Resolve packaged specialists\nthrough the outer package's catalogue when available.\n",
         "Another specialist\nis in `../<name>/instructions.md`.\n"),
    ],
    "skills/arch-patterns/references/architecture-patterns.md": [
        ("## External Resources\n\n"
         "- [Vertical Slice Architecture](https://awesome-architecture.com/topics/software-architecture-architecture-"
         "patterns-vertical-slice-architecture) — curated articles, videos, and samples\n"
         "- [Modular Monolith](https://awesome-architecture.com/topics/software-architecture-architecture-patterns-"
         "modular-monolith) — curated articles, videos, and samples\n\n", ""),
    ],
    # From DIRECTORY_REWORDS in scripts/build_plugin.py, word for word.
    "skills/arch-devops/SKILL.md": [("Maven, npm, Docker", "Maven, Node package tooling, container builds")],
    "skills/arch-event/SKILL.md": [
        ("Pin the versions the toolchain supports.", "Record which versions your tools support."),
        ("**Additive changes** — Add new fields", "**Additive changes** — New optional fields"),
    ],
    "skills/arch-fitness/SKILL.md": [
        ("npm audit --audit-level=high", "run the dependency audit at high severity"),
        ("Snyk, Trivy, npm audit", "Snyk, Trivy, a package auditor"),
        ('run: ./gradlew test --tests "*ArchitectureTest*"', "run: execute the architecture test suite"),
        ("run: ./gradlew dependencyCheck", "run: execute the dependency rule check"),
        ("run: ./gradlew benchmark", "run: execute the benchmark suite"),
    ],
}


class SourceError(Exception):
    pass


def git(clone, *args):
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, check=True).stdout


def read_source(clone):
    """Path -> bytes of every file under skills/ and framework/ in the pinned commit."""
    names = git(clone, "ls-tree", "-r", "-z", "--name-only", COMMIT, "skills/", "framework/").decode().split("\0")[:-1]
    # cat-file gives the stored bytes. A checkout or an archive could change line endings on Windows.
    return {name: git(clone, "cat-file", "blob", f"{COMMIT}:{name}") for name in names}


def target(path):
    """Where a source file goes, below plugins/archtopia/skills/. None: it is left out."""
    top, name, *rest = path.split("/")
    if top == "framework":
        return f"{LIBRARY}/framework/{name}" if name in FRAMEWORK else None
    if rest[0] == "scripts" or rest[-1] == "awesome-architecture.md":
        return None
    if name in NEW_NAMES:
        return "/".join([NEW_NAMES[name], *rest])
    if rest == ["SKILL.md"]:
        rest = ["instructions.md"]
    if rest[-1].endswith(TEMPLATE_ENDINGS):
        rest[-1] += ".txt"
    return "/".join([LIBRARY, "specialists", name, *rest])


def convert(source):
    """Target path -> bytes. Raises SourceError when a place that has to change is not there as expected."""
    result, counts = {}, dict.fromkeys(("shared", "revision", "list", "template"), 0)
    for path, data in source.items():
        goal = target(path)
        if goal is None:
            counts["list"] += path.endswith("awesome-architecture.md")
            continue
        counts["template"] += path.endswith(TEMPLATE_ENDINGS)
        if path.endswith(".md"):
            text = PASSAGE.sub("", data.decode("utf-8"))
            for old, new in REPLACE.get(path, []):
                if text.count(old) != 1:
                    raise SourceError(f"{path}: found {text.count(old)} times, not once: {old[:70]!r}")
                text = text.replace(old, new)
            counts["shared"] += text.count(SHARED[0])
            text = LINK_LIST.sub("", text.replace(*SHARED))
            if "/assets/" in path:
                counts["revision"] += text.count("baseline revision/hash")
                text = text.replace("baseline revision/hash", "baseline revision")
            text = TEMPLATE.sub(r"\1.txt", text)
            text = OLD_NAME.sub(lambda found: NEW_NAMES[found[1]], text)
            for word in ("needs-scripts", "awesome-architecture", "package-catalog", "outer package"):
                if word in text:
                    raise SourceError(f"{path}: still names {word!r}")
            data = text.encode("utf-8")
        result[goal] = data
    specialists = sum(goal.endswith("/instructions.md") for goal in result)
    for what, found, expected in (("specialists", specialists, SPECIALISTS), ("link lists", counts["list"], LINK_LISTS),
                                  ("diagram templates", counts["template"], TEMPLATES),
                                  ("templates with revision/hash", counts["revision"], REVISIONS),
                                  ("shared paragraphs", counts["shared"], SHARED_PLACES)):
        if found != expected:
            raise SourceError(f"expected {expected} {what}, found {found}")
    return result


def split_front_matter(data):
    found = re.match(rb"---\n.*?\n---\n", data, re.S)
    if not found:
        raise SourceError("a SKILL.md has no front matter")
    return found[0], data[found.end():]


def keep_front_matter(files, skills):
    """The names and descriptions of the three skills are written and tested here, not in arch-skills."""
    for name in NEW_NAMES.values():
        path = f"{name}/SKILL.md"
        files[path] = split_front_matter((skills / path).read_bytes())[0] + split_front_matter(files[path])[1]


def compare(files, skills):
    """What differs in the plugin. A file that only the plugin has is fine: other packages add some."""
    problems = []
    for path, data in files.items():
        file = skills / path
        if not file.is_file():
            problems.append(f"missing: {path}")
        elif file.read_bytes() != data:
            problems.append(f"different: {path}")
    return problems


def main(argv=None, skills=SKILLS):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("clone", type=Path, help="folder of a clone of arch-skills")
    parser.add_argument("--check", action="store_true", help="compare only")
    options = parser.parse_args(argv)
    try:
        files = convert(read_source(options.clone))
        keep_front_matter(files, skills)
    except subprocess.CalledProcessError as error:
        print(f"Cannot read commit {COMMIT} in {options.clone}: {error.stderr.decode(errors='replace').strip()}")
        return 1
    except (OSError, SourceError) as error:
        print(error)
        return 1
    if not options.check:
        for path, data in files.items():
            file = skills / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
    problems = compare(files, skills)
    for problem in problems:
        print(problem)
    print(f"{len(files)} files from arch-skills at {COMMIT[:7]}: "
          + (f"{len(problems)} differ" if problems else "as expected"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
