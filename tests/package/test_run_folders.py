import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_folders

PASSING = "import unittest\nclass T(unittest.TestCase):\n    def test_it(self):\n        open({marker!r}, 'w').close()\n"
FAILING = "import unittest\nclass T(unittest.TestCase):\n    def test_it(self):\n        self.fail()\n"


class RunFoldersTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def add(self, name, content=PASSING):
        path = self.root / "tests" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.format(marker=str(self.root / f"{path.parent.name}.ran")), encoding="utf-8")

    def run_all(self):
        code = "import sys, pathlib, run_folders; sys.exit(run_folders.main([], pathlib.Path(sys.argv[1])))"
        result = subprocess.run([sys.executable, "-c", code, str(self.root)], cwd=Path(__file__).parent,
                                capture_output=True, text=True, encoding="utf-8")
        return result.returncode, result.stdout

    def run_with_fake_commands(self, returncode, *arguments):
        with mock.patch.object(run_folders.subprocess, "run") as run, contextlib.redirect_stdout(io.StringIO()):
            run.return_value.returncode = returncode
            code = run_folders.main(list(arguments), self.root)
        return code, [(" ".join(call.args[0][1:]), call.kwargs["cwd"]) for call in run.call_args_list]

    def ran(self):
        return sorted(path.stem for path in self.root.glob("*.ran"))

    def test_runs_every_folder_but_not_the_model_cases(self):
        self.add("one/test_a.py")
        self.add("two/test_b.py")
        self.add("evals/test_c.py")
        self.add("fixtures/data.txt")
        self.add("README.md")
        code, _ = self.run_all()
        self.assertEqual((code, self.ran()), (0, ["one", "two"]))

    def test_a_failing_folder_fails_the_run_but_the_others_still_run(self):
        self.add("a/test_a.py", FAILING)
        self.add("b/test_b.py")
        code, output = self.run_all()
        self.assertEqual((code, self.ran()), (1, ["b"]))
        self.assertIn("FAILED tests/a", output)
        self.assertIn("ok     tests/b", output)

    def test_no_folder_fails(self):
        self.add("evals/test_c.py")
        code, output = self.run_all()
        self.assertEqual(code, 1)
        self.assertIn("nothing was tested", output)

    def test_installs_only_what_a_folder_asks_for(self):
        self.add("one/test_a.py")
        self.add("one/requirements.txt", "")
        self.add("one/package-lock.json", "")
        self.add("two/test_b.py")
        _, calls = self.run_with_fake_commands(0)
        one = self.root / "tests" / "one"
        self.assertEqual(len(calls), 4)
        self.assertTrue(calls[0][0].startswith("-m pip install") and calls[0][0].endswith("requirements.txt"))
        self.assertEqual(calls[1], ("ci --ignore-scripts", one))
        self.assertEqual(calls[2], (f"-m unittest discover -s {one}", self.root))
        _, calls = self.run_with_fake_commands(0, "--no-install")
        self.assertEqual(len(calls), 2)

    def test_a_failed_install_fails_the_folder(self):
        self.add("one/test_a.py")
        self.add("one/requirements.txt", "")
        code, calls = self.run_with_fake_commands(1)
        self.assertEqual((code, len(calls)), (1, 1))


if __name__ == "__main__":
    unittest.main()
