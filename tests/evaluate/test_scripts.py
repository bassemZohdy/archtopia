"""The scripts as a user runs them: exit codes, output, exact bytes and the data that they read."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from example_project import ROOT, TOOLS, bind_project, make_project, write
from dap import contracts, snapshot
from dap.contracts import DATA, PLUGIN_SCHEMA, RUBRIC, RUBRIC_VERSION, SCHEMA, read_json, validate_versions, validate_weights
from dap.scoring import evaluate_project
from dap.snapshot import Snapshot

FRAMEWORK = ROOT / "plugins/archtopia/skills/architecture-design/framework"


class ScriptTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="evaluate-scripts-")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.project = make_project(self.root / "architecture")

    def run_script(self, script, *arguments, **environment):
        # In another folder than the repository, because the scripts have to work from anywhere.
        return subprocess.run([sys.executable, str(TOOLS / script), *map(str, arguments)], cwd=self.root,
                              capture_output=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", **environment})

    def report(self, code, *arguments, script="evaluate_project.py", **environment):
        result = self.run_script(script, *arguments, **environment)
        self.assertEqual(result.returncode, code, result.stderr.decode("utf-8", "replace"))
        self.assertNotIn(b"\r", result.stdout)
        return json.loads(result.stdout.decode("utf-8"))

    def assert_not_run(self, result):
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertEqual(result.stdout, b"")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn(b"Traceback", result.stderr)

    def change(self, path, update):
        value = read_json(self.project / path)
        update(value)
        write(self.project / path, value)

    def test_exit_codes_ready_and_blocked_without_a_change_to_the_project(self):
        before = {path: path.read_bytes() for path in self.project.rglob("*") if path.is_file()}
        self.assertTrue(self.report(0, self.project)["gate"]["ready"])
        self.assertEqual({path: path.read_bytes() for path in self.project.rglob("*") if path.is_file()}, before)
        self.change("process/assessment.json", lambda a: a["requirements_quality"][0].update(result="unknown"))
        report = self.report(1, self.project)
        self.assertTrue(report["assessable"])
        self.assertFalse(report["gate"]["ready"])

    def test_missing_or_broken_input_gives_a_blocked_report_without_a_score(self):
        for name in ("missing folder", "broken JSON"):
            with self.subTest(name=name):
                if name == "broken JSON":
                    (self.project / "requirements.json").write_bytes(b"[{")
                report = self.report(1, self.root / "missing" if name == "missing folder" else self.project)
                self.assertFalse(report["assessable"])
                self.assertIsNone(report["overall_score"])

    def test_wrong_arguments_give_exit_code_2(self):
        output = self.root / "report.json"
        self.assert_not_run(self.run_script("evaluate_project.py"))
        self.assert_not_run(self.run_script("evaluate_project.py", self.project, "--output", output))
        self.assertFalse(output.exists())

    def test_missing_jsonschema_is_not_mistaken_for_a_blocked_project(self):
        (self.root / "no-jsonschema").mkdir()
        (self.root / "no-jsonschema/jsonschema.py").write_text("raise ImportError('No module named jsonschema')\n")
        result = self.run_script("evaluate_project.py", self.project, PYTHONPATH=str(self.root / "no-jsonschema"))
        self.assert_not_run(result)
        self.assertIn(b"README.md", result.stderr)
        # The other scripts do not need the package.
        self.report(0, self.project, script="project_manifest.py", PYTHONPATH=str(self.root / "no-jsonschema"))

    def test_an_unexpected_error_is_not_mistaken_for_a_blocked_project(self):
        (self.project / "requirements.json").write_bytes(b"[" * 200000 + b"]" * 200000)
        self.assert_not_run(self.run_script("evaluate_project.py", self.project))

    def test_output_is_utf_8_on_a_system_with_another_code_page(self):
        text = "Größe → geprüft"
        self.change("process/assessment.json", lambda a: a["requirements_quality"][0].update(rationale=text))
        report = self.report(0, self.project, PYTHONIOENCODING="cp1252")
        self.assertEqual(report["metrics"]["requirements_quality"]["checks"][0]["rationale"], text)

    def test_manifest_of_a_missing_project_or_a_broken_comparison(self):
        self.assert_not_run(self.run_script("project_manifest.py", self.root / "missing"))
        comparison = self.root / "comparison.json"
        for content in ("invalid JSON", "[]", '{"input_manifest": null}', "[" * 200000):
            with self.subTest(content=content[:20]):
                comparison.write_text(content, encoding="utf-8")
                self.assert_not_run(self.run_script("project_manifest.py", self.project, "--compare", comparison))

    def test_manifest_tells_whether_a_report_is_stale(self):
        policy, saved = self.root / "policy.json", self.root / "report.json"
        write(policy, read_json(self.project / "process/config.json"))
        # With --config the subject includes that file, so the approvals of the example no longer fit: exit code 1.
        for name, code, arguments, changed in (
                ("a file", 0, [], self.project / "requirements.json"),
                ("the outside configuration", 1, ["--config", policy], policy)):
            with self.subTest(name=name):
                write(saved, self.report(code, self.project, *arguments))
                compare = [self.project, "--compare", saved]
                self.assertIs(self.report(0, *compare, script="project_manifest.py")["stale"], False)
                original = changed.read_bytes()
                changed.write_bytes(original + b"\n")
                self.assertIs(self.report(0, *compare, script="project_manifest.py")["stale"], True)
                changed.write_bytes(original)

    def test_record_hashes_are_enough_to_make_a_confirmed_project_ready(self):
        state = "process/state.json"
        hashes = lambda: self.report(0, self.project, "--record-hashes", script="project_manifest.py")
        self.change(state, lambda e: (e.update(state_hash=""), e["state"]["stability"].update(before_hash="", after_hash="")))
        self.assertFalse(self.report(1, self.project)["gate"]["ready"])
        confirmed = hashes()["requirements_hash"]
        self.change(state, lambda e: e["state"]["stability"].update(before_hash=confirmed, after_hash=confirmed))
        self.assertFalse(self.report(1, self.project)["gate"]["ready"])  # the state hash is still missing
        last = hashes()["state_hash"]
        self.change(state, lambda e: e.update(state_hash=last))
        self.assertTrue(self.report(0, self.project)["gate"]["ready"])
        self.change("requirements.json", lambda r: r[0].update(statement="Something else."))
        self.assertNotEqual(hashes()["requirements_hash"], confirmed)
        self.assert_not_run(self.run_script("project_manifest.py", self.project, "--record-hashes", "--compare", "x"))

    def test_manifest_hashes_the_exact_bytes(self):
        def hashes():
            files = self.report(0, self.project, script="project_manifest.py")["files"]
            return {entry["path"]: entry["sha256"] for entry in files}
        before = hashes()
        for name in ("requirements.json", "evidence.md"):
            data = (self.project / name).read_bytes()
            self.assertNotIn(b"\r", data)
            self.assertEqual(before[name], hashlib.sha256(data).hexdigest())
            (self.project / name).write_bytes(data.replace(b"\n", b"\r\n"))
            self.assertEqual(hashes()[name], hashlib.sha256(data.replace(b"\n", b"\r\n")).hexdigest())
            self.assertNotEqual(hashes()[name], before[name])


class DataTests(unittest.TestCase):
    """The rubric belongs to this tool, the schema and the example files to the plugin once they are there."""

    def test_hashes_do_not_depend_on_the_checkout(self):
        # Git for Windows writes CRLF by default, and this repository has no .gitattributes.
        with tempfile.TemporaryDirectory() as folder:
            project = make_project(Path(folder) / "architecture")
            expected = Snapshot(project).manifest["sha256"]
            for name, source in (("RUBRIC", RUBRIC), ("SCHEMA", SCHEMA)):
                for old, new, same in ((b"\n", b"\r\n", True), (b"{", b"{ ", False)):
                    with self.subTest(name=name, same=same):
                        copy = Path(folder) / "copy.json"
                        copy.write_bytes(source.read_bytes().replace(b"\r\n", b"\n").replace(old, new))
                        with mock.patch.object(snapshot, name, copy):
                            self.assertEqual(Snapshot(project).manifest["sha256"] == expected, same)

    def test_a_rubric_of_another_version_is_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            project = make_project(Path(folder) / "architecture")
            write(Path(folder) / "rubric.json", dict(read_json(RUBRIC), rubric_version="9.9.9"))
            with mock.patch.object(snapshot, "RUBRIC", Path(folder) / "rubric.json"):
                report = evaluate_project(project)
            self.assertEqual(report["findings"], ["rubric content/version mismatch"])

    def test_the_schema_is_enforced(self):
        with tempfile.TemporaryDirectory() as folder:
            project = make_project(Path(folder) / "architecture")
            requirements = read_json(project / "requirements.json")
            del requirements[0]["owner"]
            write(project / "requirements.json", requirements)
            bind_project(project)
            self.assertIn("'owner' is a required property", evaluate_project(project)["findings"][0])

    def test_rubric_is_the_one_of_its_version(self):
        self.assertEqual(read_json(RUBRIC)["rubric_version"], RUBRIC_VERSION)
        self.assertEqual(hashlib.sha256(snapshot.contract_bytes(RUBRIC)).hexdigest(),
                         "15e258563429656910a774f50cf4d17d03e51b8892341ea8eb8c164c4a57d55c",
                         "The rubric changed. Give it a new version, here, in the file and in dap/contracts.py.")

    def test_schema_comes_from_the_plugin_when_it_is_there(self):
        self.assertEqual(SCHEMA, PLUGIN_SCHEMA if PLUGIN_SCHEMA.is_file() else DATA / "project-schema.json")
        self.assertIn(contracts.SCHEMA_VERSION, read_json(SCHEMA)["title"])
        if PLUGIN_SCHEMA.is_file() and (DATA / "project-schema.json").is_file():
            self.assertEqual(read_json(PLUGIN_SCHEMA), read_json(DATA / "project-schema.json"),
                             "The plugin has the schema now. Delete tools/evaluate/data/project-schema.json.")

    @unittest.skipUnless((FRAMEWORK / "config.example.json").is_file(), "the plugin does not have the file yet")
    def test_example_configuration_of_the_plugin_fits_the_tool(self):
        config = read_json(FRAMEWORK / "config.example.json")
        validate_versions(config)
        validate_weights(config["weights"])


if __name__ == "__main__":
    unittest.main()
