"""Copy the catalog of arch-calm into the plugin, byte for byte, or compare it with the plugin.

    git clone https://github.com/bassemZohdy/arch-calm
    python tools/import_arch_clam.py arch-calm            write the files
    python tools/import_arch_clam.py --check arch-calm    write nothing, and list every difference

Source: https://github.com/bassemZohdy/arch-calm, named arch-clam until December 2026, MIT license, at the commit
below. The script reads that commit from the history of the clone, so files changed in the clone do not matter.

The guides (README.md) are not copied. The indexes and calm.md replace them. The script is deleted after the last
comparison with arch-calm. Needs Python 3.10 or later and Git. Exit code 0: fine. 1: differences, or a wrong source.
"""

import argparse
import subprocess
import sys
from pathlib import Path

COMMIT = "26e9e0e90ba2ced88011a5fb74c1cde58f07b971"
CATALOG = Path(__file__).resolve().parents[1] / "plugins/archtopia/skills/architecture-design/catalog"
FOLDERS = ("controls/", "patterns/", "standards/", "decorators/")
MOVED = {"priorities.json": "controls/priorities.json"}
# How many files of each kind the commit holds. Another number means a wrong commit or a fault in this script.
EXPECTED = {
    ".requirement.json": 104,
    ".pattern.json": 26,
    ".standard.json": 22,
    ".decorator.json": 10,
    ".architecture.json": 2,
    ".flow.json": 1,
    "priorities.json": 1,
}


def git(clone, *args, data=None):
    return subprocess.run(["git", "-C", str(clone), *args], input=data, capture_output=True, check=True).stdout


def read_source(clone):
    """Path in the catalog -> bytes, from the pinned commit."""
    names = git(clone, "ls-tree", "-r", "-z", "--name-only", COMMIT).decode().split("\0")[:-1]
    chosen = [name for name in names if name in MOVED or name.startswith(FOLDERS) and name.endswith(".json")]
    # cat-file gives the stored bytes. A checkout or an archive could change line endings on Windows.
    return {MOVED.get(name, name): git(clone, "cat-file", "blob", f"{COMMIT}:{name}") for name in sorted(chosen)}


def count_problems(paths):
    kinds = {kind: sum(path.endswith(kind) for path in paths) for kind in EXPECTED}
    problems = [f"expected {EXPECTED[kind]} files *{kind}, found {number}"
                for kind, number in kinds.items() if number != EXPECTED[kind]]
    if sum(kinds.values()) != len(paths):
        problems.append("a JSON file of a kind that this script does not know")
    return problems


def compare(source, catalog):
    """What differs in the plugin. A file that only the plugin has is fine: later packages add some."""
    problems = []
    for path, data in source.items():
        file = catalog / path
        if not file.is_file():
            problems.append(f"missing: {path}")
        elif file.read_bytes() != data:
            problems.append(f"different: {path}")
    return problems


def main(argv=None, catalog=CATALOG):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("clone", type=Path, help="folder of a clone of arch-calm")
    parser.add_argument("--check", action="store_true", help="compare only")
    options = parser.parse_args(argv)
    try:
        source = read_source(options.clone)
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"Cannot read commit {COMMIT} in {options.clone}: "
              f"{getattr(error, 'stderr', b'').decode(errors='replace').strip() or error}")
        return 1
    problems = count_problems(source)
    if not problems and not options.check:
        for path, data in source.items():
            file = catalog / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
    problems = problems or compare(source, catalog)
    for problem in problems:
        print(problem)
    print(f"{len(source)} files from arch-calm at {COMMIT[:7]}: " + (f"{len(problems)} problems" if problems else "identical"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
