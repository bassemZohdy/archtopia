"""Run the tests of every folder under tests/, as CI does.

Usage: python tests/package/run_folders.py [--no-install]

A lane adds a folder tests/<name>/ with test_*.py files, and CI runs it without a change to the workflow.
For each such folder: install its requirements.txt, run `npm ci --ignore-scripts` when it has a package-lock.json,
then run `python -m unittest discover` on it from the repository root. tests/evals/ holds cases for models and is left
out. A folder that fails does not stop the others, but the exit code is then 1. It is also 1 when no folder is found.

--no-install skips both installs, for a computer where the packages are already there.
"""

import shutil
import subprocess
import sys
from pathlib import Path

LEFT_OUT = {"evals"}


def find_folders(root):
    return sorted(folder for folder in Path(root, "tests").glob("*")
                  if folder.is_dir() and folder.name not in LEFT_OUT and any(folder.glob("test_*.py")))


def commands(folder, install=True):
    if install and (folder / "requirements.txt").is_file():
        yield [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-r",
               str(folder / "requirements.txt")], None
    if install and (folder / "package-lock.json").is_file():
        yield [shutil.which("npm") or "npm", "ci", "--ignore-scripts"], folder  # Windows needs the path of npm.cmd
    yield [sys.executable, "-m", "unittest", "discover", "-s", str(folder)], None


def run_folder(root, folder, install):
    for command, place in commands(folder, install):
        print("$", *command, flush=True)
        try:
            if subprocess.run(command, cwd=place or root).returncode:
                return False
        except OSError as error:
            print(f"Cannot start {command[0]}: {error}", flush=True)
            return False
    return True


def main(arguments, root=Path(__file__).resolve().parents[2]):
    if arguments not in ([], ["--no-install"]):
        print(__doc__)
        return 1
    folders = find_folders(root)
    if not folders:
        print("ERROR no folder under tests/ has a test_*.py file, so nothing was tested.")
        return 1
    results = {}
    for folder in folders:
        print(f"\n=== tests/{folder.name}", flush=True)
        results[folder.name] = run_folder(root, folder, install=not arguments)
    print("\n=== Result")
    for name, passed in results.items():
        print(f"{'ok    ' if passed else 'FAILED'} tests/{name}")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
