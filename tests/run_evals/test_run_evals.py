"""Tests of tools/run_evals.py, and its check of the real case files. No model runs: see StandIn."""

import contextlib
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import run_evals  # noqa: E402

CHOICE = ROOT / run_evals.EVALS / "choice"
LIBRARY = ROOT / run_evals.PLUGIN / "skills" / "architecture-design"
SKILLS = ("architecture-design", "architecture-readiness", "architecture-review")

PROMPT = """---
tags: [{tags}]
max_turns: 5
timeout_seconds: 60
allowed_tools: [Skill, Read]
---

A request.
"""
GRADER = "---\ntype: regex\npattern: 'word'\n---\n"
JUDGE = "---\ntype: llm\n---\n\nPASS if the answer is right.\n"


def call(arguments, root, stand_in=None):
    """Run the tool in this process. Returns the exit code and what it printed.

    Without a stand-in, the part of the tool that starts `claude` is replaced by an error, even with --allow.
    """
    output = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    no_start = mock.patch.object(run_evals, "execute", side_effect=AssertionError("no stand-in, so no run"))
    with contextlib.redirect_stdout(output), contextlib.nullcontext() if stand_in else no_start:
        if stand_in and Path(shutil.which("claude")).resolve() != stand_in.file.resolve():
            raise AssertionError("`claude` is not the stand-in")
        code = run_evals.main(arguments, root=root)
    output.flush()
    return code, output.buffer.getvalue().decode("utf-8").replace("\r\n", "\n")


class StandIn:
    """An environment in which `claude` can only be stand_in.py.

    PATH holds one folder, with the stand-in. No setting or credential of Claude Code is passed on, and the home folder
    is empty, so even a real `claude` could not sign in.
    """

    def __init__(self, folder):
        self.programs, self.record, home = folder / "programs", folder / "record.jsonl", folder / "home"
        self.programs.mkdir()
        home.mkdir()
        script = Path(__file__).with_name("stand_in.py")
        if os.name == "nt":
            self.file = self.programs / "claude.cmd"
            self.file.write_text(f'@"{sys.executable}" "{script}" %*\n', encoding="utf-8")
        else:
            self.file = self.programs / "claude"
            self.file.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n', encoding="utf-8")
            self.file.chmod(0o755)
        kept = {name: os.environ[name] for name in ("SYSTEMROOT", "COMSPEC", "PATHEXT", "TEMP", "TMP", "TMPDIR")
                if name in os.environ}
        self.environment = {**kept, "PATH": str(self.programs), "HOME": str(home), "USERPROFILE": str(home),
                            "STAND_IN_RECORD": str(self.record), "PYTHONDONTWRITEBYTECODE": "1"}

    def starts(self):
        return [json.loads(line) for line in self.record.read_text(encoding="utf-8").splitlines()] \
            if self.record.exists() else []


class WithRepository(unittest.TestCase):
    """A small repository with a plugin and four good cases."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="test ")  # a space, because real folders have them
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name).resolve()
        self.root = self.folder / "repository"
        for skill in SKILLS:
            self.write(f"{run_evals.PLUGIN}/skills/{skill}/SKILL.md", f"# {skill}\n")
        self.write(f"{run_evals.SPECIALISTS}/arch-security/instructions.md", "# Security\n")
        self.write("tests/evals/suites.json", (ROOT / "tests/evals/suites.json").read_text(encoding="utf-8"))
        self.write("tests/evals/reverse/example/main.py", "print('example code, not a case')\n")
        self.case("choice/first", "smoke, architecture-review")
        self.case("choice/second", "sanity")
        self.case("areas/trust/third", "sanity, java, data, arch-security")
        self.case("areas/runtime/fourth", "regression, python, data, resilience")

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8", newline="\n")
        return file

    def case(self, path, tags, grader=GRADER):
        self.write(f"tests/evals/{path}/prompt.md", PROMPT.format(tags=tags))
        self.write(f"tests/evals/{path}/graders/words.md", grader)

    def plan(self, *arguments):
        """Without --allow, so nothing can start."""
        self.assertNotIn("--allow", arguments)
        return call(list(arguments), self.root)

    def chosen(self, *arguments):
        code, output = self.plan(*arguments)
        self.assertEqual(code, 0, output)
        return re.findall(r"^\S+/(\S+) +(?:smoke|sanity|regression) ", output, re.M)


class RealCases(unittest.TestCase):
    """What CI has to keep right in tests/evals/."""

    def cases(self):
        return run_evals.load(ROOT)[1]

    def test_check_passes(self):
        code, output = call(["check"], ROOT)
        self.assertEqual(code, 0, output)

    def test_suites(self):
        suites = run_evals.load_suites(ROOT)
        skills = [skill for names in suites["suites"].values() for skill in names]
        specialists = [skill for skill in skills if skill.startswith("arch-")]
        self.assertEqual(len(specialists), 33)
        self.assertEqual(len(set(specialists)), 33)
        self.assertEqual(set(skills) - set(specialists), set(SKILLS))

    def test_command_in_the_readme_lists_the_ten_cases_of_the_usage_trial(self):
        readme = (CHOICE / "README.md").read_text(encoding="utf-8")
        command = "python tools/run_evals.py --tag usage-trial"
        self.assertIn(f"\n{command}\n", readme)
        code, output = call(command.split()[2:], ROOT)
        self.assertEqual(code, 0)
        self.assertIn("\nRuns: 10 (", output)
        self.assertIn("\nJudge calls on top: 0\n", output)
        self.assertIn("Nothing ran", output)
        cases = [case for case in self.cases() if "usage-trial" in case.tags]
        self.assertEqual(sum(case.category == "smoke" for case in cases), 3)
        self.assertEqual(sum(case.category != "smoke" and bool(set(case.tags) & set(SKILLS)) for case in cases), 5)
        self.assertEqual(sum(not set(case.tags) & set(SKILLS) for case in cases), 2)

    def test_old_requests_can_be_compared(self):
        tags = [case.tags for case in self.cases()]
        self.assertEqual(sum("old-plain" in entry for entry in tags), 6)
        self.assertEqual(sum("old-review" in entry for entry in tags), 7)

    def test_three_smoke_cases_without_a_judge(self):
        cases = [case for case in self.cases() if case.category == "smoke"]
        self.assertEqual(sorted(set(case.tags) & set(SKILLS) for case in cases), [{skill} for skill in SKILLS])
        self.assertFalse(any(case.paid for case in cases))

    def test_smoke_marker_is_the_last_line_of_the_file_and_nowhere_else(self):
        for case in self.cases():
            if case.category != "smoke":
                continue
            with self.subTest(case.name):
                request = run_evals.read_front_matter(case.folder / "prompt.md")[1]
                grader = case.folder / "graders" / "marker.md"
                pattern = run_evals.read_front_matter(grader)[0]["pattern"]
                file = LIBRARY / re.search(r"`(.+?)`", request)[1]
                last = file.read_text(encoding="utf-8").strip().split("\n")[-1]
                self.assertRegex(last, pattern, f"The last line of {file} changed. Put words from it, which stand "
                                                f"nowhere else in the plugin, into {grader}")
                others = [path for path in LIBRARY.parents[1].rglob("*") if path.is_file() and path != file
                          and re.search(pattern, path.read_bytes().decode("utf-8", "replace"))]
                self.assertEqual(others, [], "A model could know the words without reading the file")
                self.assertNotRegex(request, pattern)
                self.assertNotRegex("The last line is: LAYOUT-TEST: brave-tiger", pattern)

    def test_graders_accept_only_the_expected_skill(self):
        def passes(case, calls):
            for file in (case.folder / "graders").glob("*.md"):
                fields = run_evals.read_front_matter(file)[0]
                self.assertEqual((fields["type"], fields["tool"]), ("tool_used", "Skill"))
                # With arm: both, a run with and without the plugin would score this grader alone and hide a miss.
                self.assertNotIn("arm", fields)
                number = sum(bool(re.search(fields["input_match"], entry)) for entry in calls)
                if not fields.get("min", 1) <= number <= fields.get("max", number):
                    return False
            return True

        for case in self.cases():
            if case.suite != "choice" or case.category == "smoke":
                continue
            expected = set(case.tags) & set(SKILLS)
            self.assertLessEqual(len(expected), 1)
            for prefix in ("", "archtopia:"):
                for skill in SKILLS:
                    called = json.dumps({"skill": prefix + skill, "args": "x"})
                    with self.subTest(case.name, skill=skill):
                        self.assertEqual(passes(case, [called]), {skill} == expected)
                        self.assertEqual(passes(case, [called.replace(": ", ":")]), {skill} == expected)
            self.assertEqual(passes(case, []), not expected, case.name)
            self.assertEqual(passes(case, ['{"skill": "simplify"}']), not expected, case.name)
            self.assertFalse(passes(case, [json.dumps({"skill": skill}) for skill in SKILLS]), case.name)

    def test_copies_of_example_files_are_the_same(self):
        copies = {}
        for file in CHOICE.glob("*/files/*"):
            if file.name != "README.md":
                copies.setdefault(file.name, set()).add(file.read_bytes())
        self.assertTrue(copies)
        self.assertEqual([name for name, contents in copies.items() if len(contents) > 1], [])

    @unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "needs the Git repository")
    def test_results_are_ignored_by_git(self):
        ignored = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "-q", f"{run_evals.RESULTS}/x.json"])
        self.assertEqual(ignored.returncode, 0)


class CheckFaults(WithRepository):
    """Each fault has to be reported, and has to stop a run."""

    def fault(self, message, path=None, text=None):
        if path:
            self.write(f"tests/evals/{path}", text)
        code, output = self.plan("check")
        self.assertEqual(code, 1, output)
        self.assertIn(message, output)
        code, output = self.plan()
        self.assertEqual(code, 1)
        self.assertIn("REFUSED Correct the case files first", output)

    def prompt(self, message, old, new):
        good = PROMPT.format(tags="sanity")
        self.assertIn(old, good)
        self.fault(message, "choice/second/prompt.md", good.replace(old, new))

    def grader(self, message, text):
        self.fault(message, "choice/second/graders/words.md", f"---\n{text}\n---\n")

    def test_good_cases_pass(self):
        code, output = self.plan("check")
        self.assertEqual(code, 0, output)
        self.assertIn("4 good cases, 0 errors", output)

    def test_no_category(self):
        self.prompt("exactly one category", "[sanity]", "[java]")

    def test_two_categories(self):
        self.prompt("exactly one category", "[sanity]", "[sanity, smoke]")

    def test_unknown_tag(self):
        self.prompt("The tag 'jva' is unknown", "[sanity]", "[sanity, jva]")

    def test_tag_of_another_suite(self):
        self.prompt("belongs to another suite, areas/trust", "[sanity]", "[sanity, arch-security]")

    def test_own_number_of_runs(self):
        self.prompt("'runs' is not allowed", "max_turns: 5", "max_turns: 5\nruns: 50")

    def test_own_model(self):
        self.prompt("'model' is not allowed", "max_turns: 5", "max_turns: 5\nmodel: some-model")

    def test_unknown_field(self):
        self.prompt("'max_turn' is unknown", "max_turns", "max_turn")

    def test_no_turns(self):
        self.prompt("'max_turns' is required", "max_turns: 5\n", "")

    def test_too_many_turns(self):
        self.prompt("'max_turns' is required, from 1 to", "max_turns: 5", f"max_turns: {run_evals.MAX_TURNS + 1}")

    def test_too_much_time(self):
        self.prompt("'timeout_seconds' is required, from 1 to", "timeout_seconds: 60",
                    f"timeout_seconds: {run_evals.MAX_SECONDS + 1}")

    def test_turns_as_text(self):
        self.prompt("'max_turns' has the wrong kind of value", "max_turns: 5", "max_turns: 'five'")

    def test_tool_that_needs_a_grant(self):
        for tool in ("Bash", "Write", "Edit", "'Bash(calm *)'", "WebFetch"):
            with self.subTest(tool):
                self.prompt(f"The tool {tool if tool[0] == chr(39) else repr(tool)} needs a grant", "[Skill, Read]",
                            f"[Skill, {tool}]")

    def test_other_grants_in_the_calm_suite(self):
        for tool in ("Bash", "'Bash(*)'", "'Bash(calm:*)'", "'Bash(npm *)'", "'Write(//etc/**)'", "WebFetch"):
            with self.subTest(tool):
                self.write("tests/evals/calm/fifth/graders/words.md", GRADER)
                self.write("tests/evals/calm/fifth/prompt.md", PROMPT.format(tags="regression").replace(
                    "[Skill, Read]", f"[Skill, Write, Edit, 'Bash(calm *)', {tool}]"))
                self.fault("needs a grant. The runner gives only Write, Edit, Bash(calm *), and only to the suite calm")

    def test_no_request(self):
        self.prompt("The request is missing", "\nA request.\n", "")

    def test_no_front_matter(self):
        self.prompt("has to start with fields", "---\ntags", "tags")

    def test_front_matter_that_is_not_simple(self):
        for new in ("max_turns: 5\nmax_turns: 6", "max_turns: 5\n- x", "max_turns: 5\ndescription: a: b",
                    "max_turns: 5\ndescription: yes", "max_turns: 5\ndescription: *x", "max_turns: 5\n  inner: 1",
                    "max_turns: 5\ndescription: a # b"):
            with self.subTest(new):
                self.prompt("Not usable: line", "max_turns: 5", new)

    def test_no_grader(self):
        (self.root / "tests/evals/choice/second/graders/words.md").unlink()
        self.fault("The case has no grader")

    def test_unknown_suite(self):
        self.case("chioce/fifth", "sanity")
        self.fault("'chioce' is not a suite")

    def test_case_not_directly_in_its_suite(self):
        self.case("choice/group/fifth", "sanity")
        self.fault("'choice/group' is not a suite")

    def test_bad_name(self):
        self.case("choice/Fifth Case", "sanity")
        self.fault("Use lower-case letters")

    def test_two_cases_with_one_name(self):
        self.case("review/second", "sanity")
        self.fault("There is another case with this name")

    def test_graders(self):
        for message, text in (
                ("'type' has to be one of", "type: regexp\npattern: 'x'"),
                ("'type' has to be one of", "pattern: 'x'"),
                ("'pattern' is missing", "type: regex"),
                ("'patern' is unknown", "type: regex\npatern: 'x'"),
                ("is not usable", "type: regex\npattern: '('"),
                ("'match' is contains", "type: regex\npattern: 'x'\nmatch: not-contains"),
                ("'flags' has to hold", "type: regex\npattern: 'x'\nflags: q"),
                ("'target' or 'focus' is one of", "type: regex\npattern: 'x'\ntarget: message"),
                ("'target' or 'focus' is one of", "type: regex\npattern: 'x'\ntarget:\n  source: file"),
                ("'tool' is missing", "type: tool_used"),
                ("'max' is below 'min'", "type: tool_used\ntool: Skill\nmax: 0"),
                ("'min' has the wrong kind", "type: tool_used\ntool: Skill\nmin: true"),
                ("'before' and 'after' name a tool", "type: tool_order\nafter: Read\nbefore:\n  name: Skill"),
                ("'path' is missing", "type: file_exists"),
                ("The criteria for the judge are missing", "type: llm"),
                ("is not in the folder of the case", "type: baseline\nbaseline_file: old.jsonl\ncriteria: good"),
                ("'weight' has to be above 0", "type: regex\npattern: 'x'\nweight: 0"),
                ("'arm' is either", "type: regex\npattern: 'x'\narm: without")):
            with self.subTest(text):
                self.grader(message, text)
        self.fault("Only a grader with a judge has text", "choice/second/graders/words.md", GRADER + "\nmore\n")

    def test_good_graders(self):
        for text in ("type: tool_used\ntool: Skill\nmin: 0\nmax: 0\narm: both",
                     "type: tool_order\nafter: Read\nbefore:\n  tool: Skill\n  input_match: 'a\\s*b'",
                     "type: regex\npattern: 'x'\nweight: 0.5\nmatch: count:2\ntarget:\n  source: file\n  path: a.md",
                     "# a note\ntype: file_exists\npath: '*.md'\nexists: false"):
            with self.subTest(text):
                self.write("tests/evals/choice/second/graders/words.md", f"---\n{text}\n---\n")
                code, output = self.plan("check")
                self.assertEqual(code, 0, output)

    def test_files(self):
        self.fault("The runner writes this file", "choice/second/case.yaml", "name: second\n")
        (self.root / "tests/evals/choice/second/case.yaml").unlink()
        (self.root / "tests/evals/choice/second/files/empty").mkdir(parents=True)
        code, output = self.plan("check")
        self.assertEqual(code, 1)
        self.assertIn("choice/second/files: It holds no file", output)
        self.write("tests/evals/choice/second/files/a.md", "text\n")
        self.assertEqual(self.plan("check")[0], 0)

    def test_case_yaml_alone_is_not_a_case(self):
        (self.root / "tests/evals/choice/second/prompt.md").unlink()
        self.fault("second/prompt.md: Not usable", "choice/second/case.yaml", "name: second\n")

    def suites(self, change):
        file = self.root / "tests/evals/suites.json"
        data = json.loads(file.read_text(encoding="utf-8"))
        change(data)
        file.write_text(json.dumps(data), encoding="utf-8")

    def test_specialist_in_two_suites(self):
        self.suites(lambda data: data["suites"]["review"].append("arch-security"))
        self.fault("'arch-security' stands in more than one suite")

    def test_specialist_in_no_suite(self):
        self.write(f"{run_evals.SPECIALISTS}/arch-new/instructions.md", "# New\n")
        self.fault("'arch-new' is in the plugin, but in no suite")

    def test_tag_with_two_meanings(self):
        self.suites(lambda data: data["stacks"].append("data"))
        self.fault("'data' is used for two things")

    def test_broken_suites(self):
        for text in ("{", "[]", '{"suites": {}}'):
            self.write("tests/evals/suites.json", text)
            code, output = self.plan("check")
            self.assertEqual(code, 1)
            self.assertIn("suites.json is not usable", output)

    def test_missing_cases_are_a_note_or_an_error(self):
        code, output = self.plan("check")
        self.assertEqual(code, 0)
        self.assertRegex(output, "NOTE specialists without a case: .*arch-ai")
        self.assertNotRegex(output, "without a case: .*arch-security")
        self.assertIn("NOTE stacks without a case: typescript\n", output)
        self.assertIn("NOTE pattern groups without a case: ai, integration, messaging, structure\n", output)
        code, output = self.plan("check", "--complete")
        self.assertEqual(code, 1)
        self.assertIn("ERROR stacks without a case: typescript\n", output)

    def test_paid_graders_are_listed(self):
        self.case("choice/second", "sanity", JUDGE)
        self.assertIn("PAID choice/second: 1 graders", self.plan("check")[1])


class Choosing(WithRepository):
    def test_categories_contain_the_level_before(self):
        self.assertEqual(self.chosen("--category", "smoke"), ["first"])
        self.assertEqual(self.chosen("--category", "sanity"), ["third", "first", "second"])
        self.assertEqual(self.chosen("--category", "regression"), ["fourth", "third", "first", "second"])
        self.assertEqual(self.chosen(), ["fourth", "third", "first", "second"])

    def test_other_filters(self):
        self.assertEqual(self.chosen("--suite", "choice"), ["first", "second"])
        self.assertEqual(self.chosen("--suite", "areas"), ["fourth", "third"])
        self.assertEqual(self.chosen("--stack", "java"), ["third"])
        self.assertEqual(self.chosen("--stack", "java", "--stack", "python"), ["fourth", "third"])
        self.assertEqual(self.chosen("--pattern", "data"), ["fourth", "third"])
        self.assertEqual(self.chosen("--tag", "arch-security"), ["third"])
        self.assertEqual(self.chosen("--case", "f*"), ["fourth", "first"])

    def test_several_filters_narrow(self):
        self.assertEqual(self.chosen("--pattern", "data", "--category", "sanity"), ["third"])

    def test_refusals(self):
        for arguments, message in ((["--suite", "chioce"], "--suite chioce is unknown"),
                                   (["--stack", "cobol"], "--stack cobol is unknown"),
                                   (["--pattern", "java"], "--pattern java is unknown"),
                                   (["--tag", "none"], "--tag none is unknown"),
                                   (["--case", "fith"], "No case has the name fith"),
                                   (["--stack", "java", "--suite", "choice"], "No case fits these filters"),
                                   (["check", "--fast"], "Use `check`")):
            with self.subTest(arguments):
                code, output = self.plan(*arguments)
                self.assertEqual(code, 1)
                self.assertIn(f"REFUSED {message}", output)

    @unittest.skipUnless(shutil.which("git"), "needs Git")
    def test_changed_files(self):
        def git(*arguments):
            subprocess.run(["git", "-C", str(self.root), "-c", "user.name=x", "-c", "user.email=x",
                            "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *arguments],
                           check=True, capture_output=True)

        git("init", "-b", "main")
        git("add", "-A")
        git("commit", "-m", "first")
        code, output = self.plan("--changed", "main")
        self.assertEqual(code, 1)
        self.assertIn("No case fits", output)
        # A case that changed: its suite, and nothing else.
        self.write("tests/evals/areas/runtime/fourth/note.txt", "new and not in a commit\n")
        self.assertEqual(self.chosen("--changed", "main"), ["fourth"])
        # A specialist that changed: its suite, and the smoke case, because the plugin changed.
        git("checkout", "-b", "work")
        git("add", "-A")
        git("commit", "-m", "second")
        self.write(f"{run_evals.SPECIALISTS}/arch-security/instructions.md", "# Security, changed\n")
        self.assertEqual(self.chosen("--changed", "work"), ["third", "first"])
        self.assertEqual(self.chosen("--changed", "main"), ["fourth", "third", "first"])
        self.assertEqual(self.chosen("--changed", "main", "--category", "sanity"), ["third", "first"])
        for ref in ("nowhere", "--output=x"):
            code, output = self.plan(f"--changed={ref}")
            self.assertEqual(code, 1)
            self.assertIn("REFUSED Git cannot compare", output)


class Running(WithRepository):
    def setUp(self):
        super().setUp()
        self.stand_in = StandIn(self.folder)
        patch = mock.patch.dict(os.environ, self.stand_in.environment, clear=True)
        patch.start()
        self.addCleanup(patch.stop)
        self.before = self.files()

    def files(self):
        """Everything in the repository except the results."""
        results = self.root / run_evals.RESULTS
        return {path: path.read_bytes() for path in self.root.rglob("*") if path.is_file()
                and results not in path.parents}

    def run_tool(self, *arguments, mode="pass"):
        with mock.patch.dict(os.environ, {"STAND_IN_MODE": mode}):
            code, output = call(list(arguments), self.root, self.stand_in)
        self.assertEqual(self.files(), self.before, "Something changed in the repository")
        for start in self.stand_in.starts():
            self.assertFalse(Path(start["folder"]).exists(), "The temporary folder is still there")
        return code, output

    def option(self, name, start=0):
        arguments = self.stand_in.starts()[start]["arguments"]
        return arguments[arguments.index(name) + 1]

    def test_no_test_can_start_the_real_program(self):
        with self.assertRaisesRegex(AssertionError, "no stand-in, so no run"):
            call(["--allow", "4"], self.root)
        other = self.folder / "other"
        other.mkdir()
        shutil.copy(self.stand_in.file, other)
        with mock.patch.dict(os.environ, {"PATH": str(other)}):
            with self.assertRaisesRegex(AssertionError, "is not the stand-in"):
                call(["--allow", "4"], self.root, self.stand_in)
        self.assertEqual(self.stand_in.starts(), [])

    def test_stand_in_gets_no_credentials(self):
        self.assertEqual([name for name in os.environ if name.startswith(("ANTHROPIC", "CLAUDE", "AWS"))], [])
        self.assertEqual([file.name for file in self.stand_in.programs.iterdir()], [self.stand_in.file.name])

    def test_only_the_plan_without_the_flag(self):
        code, output = self.run_tool()
        self.assertEqual(code, 0)
        self.assertIn("Nothing ran. To run it, add: --allow 4", output)
        self.assertEqual(self.stand_in.starts(), [])
        self.assertFalse((self.root / run_evals.RESULTS).exists())

    def test_number_of_runs(self):
        self.case("choice/second", "sanity", JUDGE)
        self.before = self.files()
        code, output = self.run_tool("--repeat", "3", "--with-without", "--model", "a", "--model", "b")
        self.assertIn("Runs: 48 (4 cases x 3 repeats x 2 arms x 2 models)", output)
        self.assertIn("Judge calls on top: 36\n", output)
        self.assertIn("choice/second         sanity      at most 5 turns and 60 s, 1 paid graders", output)

    def test_more_than_allowed(self):
        for arguments in (["--allow", "3"], ["--allow", "7", "--with-without"], ["--allow", "7", "--repeat", "2"],
                          ["--allow", "7", "--model", "a", "--model", "b"]):
            with self.subTest(arguments):
                code, output = self.run_tool(*arguments)
                self.assertEqual(code, 1)
                self.assertRegex(output, r"REFUSED The plan needs \d runs, but only \d are allowed. Nothing ran")
        self.assertEqual(self.stand_in.starts(), [])

    def test_bad_numbers_and_shortened_options(self):
        for arguments in (["--allow", "0"], ["--allow", "-1"], ["--allow", "many"], ["--allow"], ["--all", "9"],
                          ["--allow", "9", "--repeat", "0"]):
            with self.subTest(arguments), self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.run_tool(*arguments)
        self.assertEqual(self.stand_in.starts(), [])

    def test_no_claude(self):
        self.stand_in.file.unlink()
        self.assertIsNone(shutil.which("claude"))
        with self.assertRaisesRegex(run_evals.Refused, "`claude` was not found"):
            run_evals.execute(self.root, run_evals.load(self.root)[1], run_evals.parse(["--allow", "4"]), 4)

    def test_command_and_copy(self):
        code, output = self.run_tool("--allow", "4", "--suite", "choice")
        self.assertEqual(code, 0, output)
        start, = self.stand_in.starts()
        arguments = start["arguments"]
        results, = (self.root / run_evals.RESULTS).glob("*/1")
        self.assertEqual(arguments[:2], ["plugin", "eval"])
        self.assertEqual(Path(arguments[2]), Path(start["folder"]) / "archtopia")
        self.assertEqual(arguments[3:], ["--runs", "1", "--ablation", "none", "--no-publish", "--trust-plugin",
                                         "--keep-temp", "--output-dir", str(results)])
        self.assertEqual([file for file in start["files"] if file.startswith("evals/")],
                         [f"evals/choice/{name}/{file}" for name in ("first", "second")
                          for file in ("graders/words.md", "prompt.md")])
        self.assertIn("skills/architecture-design/specialists/arch-security/instructions.md", start["files"])
        self.assertEqual(Path(start["scratch"]).parent, Path(start["folder"]))
        self.assertNotIn(self.root, Path(start["folder"]).parents)

    def test_files_lie_in_the_working_folder(self):
        self.write("tests/evals/choice/second/files/app.py", "print(1)\n")
        self.write("tests/evals/choice/second/files/it's here/.hidden", "x\n")
        self.before = self.files()
        code, output = self.run_tool("--allow", "2", "--suite", "choice")
        self.assertEqual(code, 0, output)
        start, = self.stand_in.starts()
        self.assertIn("--scaffold", start["arguments"])
        self.assertEqual(list(start["scaffolds"]), ["second"])
        if os.name != "nt":  # the stand-in ran the script as the tool does
            self.assertEqual(start["scaffolds"]["second"], ["app.py", "it's here/.hidden"])

    def calm_cases(self):
        """One case that writes, one that also calls the CLI, and what the CLI needs."""
        for name, tools in (("writes", "Write, Edit"), ("calls", "Write, Edit, 'Bash(calm *)'")):
            self.case(f"calm/{name}", "regression")
            prompt = self.root / f"tests/evals/calm/{name}/prompt.md"
            prompt.write_text(prompt.read_text(encoding="utf-8").replace("Read]", f"Read, {tools}]"), encoding="utf-8")
            self.write(f"tests/evals/calm/{name}/files/README.md", "A system.\n")
        script = self.write(f"{run_evals.CALM_MODULES}/{run_evals.CALM_SCRIPT}", "the CLI\n")
        self.write(f"{run_evals.CALM_MODULES}/.bin/calm", "a link in a real folder\n")
        for name in ("node", "bwrap", "socat"):
            program = self.stand_in.programs / name
            program.write_text('#!/bin/sh\necho "$2 with $(/bin/cat "$1")"\n', encoding="utf-8")
            program.chmod(0o755)
        self.before = self.files()
        return script

    @unittest.skipIf(os.name == "nt", "Windows has no sandbox")
    def test_grants_only_for_the_cases_that_ask(self):
        self.calm_cases()
        code, output = self.run_tool("--allow", "6")
        self.assertEqual(code, 0, output)
        self.assertRegex(output, r"calm/calls .*, may use Write, Edit, Bash\(calm \*\)\n")
        starts = {tuple(sorted(file.split("/")[-2] for file in start["files"]
                               if file.startswith("evals/") and file.endswith("/prompt.md"))): start
                  for start in self.stand_in.starts()}
        self.assertEqual(sorted(starts), [("calls",), ("first", "fourth", "second", "third"), ("writes",)])
        free, writes, calls = (starts[key] for key in sorted(starts, key=len, reverse=True)[:1] + [("writes",), ("calls",)])
        self.assertNotIn("--allow-tools", free["arguments"])
        self.assertEqual(writes["arguments"][-3:], ["--allow-tools", "Write", "Edit"])
        self.assertEqual(calls["arguments"][-4:], ["--allow-tools", "Write", "Edit", "Bash(calm *)"])
        self.assertIsNone(free["calm"])
        self.assertIsNone(writes["calm"])
        self.assertEqual(calls["calm"][1], "--version with the CLI")
        self.assertIn(Path(calls["folder"]), Path(calls["calm"][0]).parents)
        self.assertEqual([file for file in calls["files"] if "/.bin/" in file], [])
        self.assertIn("All 1 runs of 1 planned", output)
        self.assertIn("All 4 runs of 4 planned", output)
        kept = sorted(file.name for file in (self.root / run_evals.RESULTS).glob("*/*/files/**/*") if file.is_file())
        self.assertEqual(kept, ["new.architecture.json", "new.architecture.json"])

    @unittest.skipIf(os.name == "nt", "Windows has no sandbox")
    def test_blocked_shell_does_not_count(self):
        self.calm_cases()
        code, output = self.run_tool("--allow", "4", "--suite", "calm", "--model", "a", "--model", "b",
                                     mode="read-only")
        self.assertEqual(code, 2)
        self.assertEqual(output.count("DOES NOT COUNT"), 1)
        self.assertEqual(len(self.stand_in.starts()), 2, "The next model was started")
        self.assertEqual(self.run_tool("--allow", "1", "--case", "writes", mode="read-only")[0], 0)

    @unittest.skipIf(os.name == "nt", "Windows has no sandbox")
    def test_missing_for_the_cli(self):
        script = self.calm_cases()
        run = ("--allow", "4", "--suite", "calm")
        self.refused("without the plugin, the sandbox hides the CLI too", *run, "--with-without")
        script.unlink()
        self.before = self.files()
        self.refused("npm ci --prefix tests/catalog", *run)
        script.write_text("the CLI\n", encoding="utf-8")
        self.before = self.files()
        (self.stand_in.programs / "node").unlink()
        self.refused("`node` was not found", *run)
        with mock.patch.object(sys, "platform", "linux"):
            (self.stand_in.programs / "bwrap").unlink()
            self.refused("Install bwrap (packages", *run)
        cases, options = run_evals.load(self.root)[1], run_evals.parse([])
        with mock.patch.object(run_evals.os, "name", "nt"):
            with self.assertRaisesRegex(run_evals.Refused, "Use WSL2"):
                run_evals.check_grants(self.root, cases, options)
        self.assertEqual(self.stand_in.starts(), [])
        self.assertEqual(self.run_tool("--allow", "1", "--case", "writes")[0], 0)

    def refused(self, message, *arguments):
        code, output = self.run_tool(*arguments)
        self.assertEqual(code, 1)
        self.assertRegex(output, "REFUSED .*" + re.escape(message))

    def test_options(self):
        code, output = self.run_tool("--case", "first", "--allow", "8", "--with-without", "--repeat", "2", "--model",
                                     "a", "--model", "b", "--judge-model", "c")
        self.assertEqual(code, 0, output)
        self.assertEqual(len(self.stand_in.starts()), 2)
        self.assertEqual([self.option("--model", 0), self.option("--model", 1)], ["a", "b"])
        self.assertEqual(self.option("--judge-model"), "c")
        self.assertEqual(self.option("--runs"), "2")
        self.assertEqual(self.option("--ablation"), "with-without")
        self.assertNotEqual(self.option("--output-dir", 0), self.option("--output-dir", 1))
        self.assertIn("first, without the plugin: for comparison;", output)
        self.assertIn("score with minus without the plugin: +0.50", output)
        self.assertIn("All 4 runs of 4 planned", output)

    def test_summary_and_raw_result(self):
        code, output = self.run_tool("--case", "first", "--allow", "1")
        self.assertIn("first, with the plugin: passed; tokens in 3,120 (from cache 3,000), out 50; 4 s; "
                      "list-price estimate $0.01\n", output)
        folder = Path(re.search(r"Raw result: (.+)", output)[1])
        self.assertEqual(sorted(file.name for file in folder.iterdir()),
                         ["aggregate-result.json", "trace-first-with-1.jsonl"])

    def test_unknown_usage_is_not_a_number(self):
        code, output = self.run_tool("--case", "first", "--allow", "1", mode="no-usage")
        self.assertEqual(code, 0, output)
        self.assertIn("tokens in unknown (from cache unknown), out unknown; unknown s; list-price estimate $unknown",
                      output)

    def test_failed_case(self):
        code, output = self.run_tool("--case", "first", "--allow", "1", mode="fail")
        self.assertEqual(code, 1)
        self.assertIn("first, with the plugin: FAILED (score 0.5)", output)
        self.assertIn("error: timed out after 180s", output)

    def test_partial_run_stops_before_the_next_model(self):
        code, output = self.run_tool("--case", "first", "--allow", "2", "--model", "a", "--model", "b", mode="partial")
        self.assertEqual(code, 2)
        self.assertIn("PARTIAL: auth_failed", output)
        self.assertEqual(len(self.stand_in.starts()), 1)

    def test_crash_without_a_result(self):
        with contextlib.redirect_stderr(io.StringIO()):
            code, output = self.run_tool("--case", "first", "--allow", "1", mode="crash")
        self.assertEqual(code, 1)
        self.assertIn("No usable result file", output)

    def test_error_while_copying(self):
        places, original = [], run_evals.prepare

        def broken(root, cases, place):
            places.append(place)
            original(root, cases, place)
            raise OSError("disk full")

        with mock.patch.object(run_evals, "prepare", broken), self.assertRaises(OSError):
            self.run_tool("--allow", "4")
        self.assertFalse(places[0].exists())
        self.assertEqual(self.files(), self.before)
        self.assertEqual(self.stand_in.starts(), [])

    @unittest.skipIf(os.name == "nt", "Windows has no signals of this kind")
    def test_stopping_leaves_nothing_behind(self):
        driver = ("import signal, sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); import run_evals; "
                  "signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); "
                  "sys.exit(run_evals.main(sys.argv[3:], root=Path(sys.argv[2])))")
        for number, sent, code in ((1, signal.SIGINT, 130), (2, signal.SIGTERM, 143)):
            with self.subTest(sent):
                process = subprocess.Popen(
                    [sys.executable, "-c", driver, str(ROOT / "tools"), str(self.root), "--allow", "4"],
                    env={**os.environ, "STAND_IN_MODE": "hang"}, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                    text=True, start_new_session=True)
                while "hanging" not in process.stdout.readline():
                    self.assertIsNone(process.poll())
                if sent == signal.SIGINT:  # a terminal sends it to the whole group
                    os.killpg(process.pid, sent)
                else:
                    process.send_signal(sent)
                process.communicate(timeout=30)
                self.assertEqual(process.returncode, code)
                self.assertEqual(len(self.stand_in.starts()), number)
                self.assertFalse(Path(self.stand_in.starts()[-1]["folder"]).exists())
                self.assertEqual(self.files(), self.before)


if __name__ == "__main__":
    unittest.main()
