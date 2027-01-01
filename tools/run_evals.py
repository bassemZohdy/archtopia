"""Choose eval cases, print how many model runs they need, and run them only within an allowed number.

    python tools/run_evals.py --category smoke              print the plan; nothing runs
    python tools/run_evals.py --category smoke --allow 3    run it, if it needs at most 3 runs
    python tools/run_evals.py check                         check all case files, without a model

A run is one case, once, on one model, with or without the plugin. Every run uses the subscription of the person who
is signed in. Several filters narrow the choice; one filter given twice widens it. The runner copies the plugin and the
chosen cases to a temporary folder and starts `claude plugin eval` there, so nothing is written into the plugin.

Only the cases of the suite `calm` may write files, and some of them may call the CALM CLI. They start on their own, so
no other case gets these grants. The CLI comes from the tests of the catalog: npm ci --prefix tests/catalog

Needs Python 3.10 or later, Git for --changed, and Claude Code for a run. Exit code 0: fine. 1: refused, a mistake in
the case files, or a case that did not pass. Other codes come from `claude plugin eval`: 2 is a partial run, 130 an
interrupted one.
"""

import argparse
import fnmatch
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = "plugins/archtopia"
SPECIALISTS = f"{PLUGIN}/skills/architecture-design/specialists"
EVALS = "tests/evals"
RESULTS = f"{EVALS}/results"  # git-ignored
FILES = "files"  # in a case: what the model finds in its working folder

CATEGORIES = ("smoke", "sanity", "regression")  # each level contains the one before it
MAX_TURNS, MAX_SECONDS = 60, 1800  # upper limits for one run
STOP_SECONDS = 60  # after Ctrl+C, for claude to write what it has
JUDGE_CALLS = 3  # by a judge model, for each paid grader and run

# The tools that a case gets without a grant.
FREE_TOOLS = {"Read", "Glob", "Grep", "Skill", "Agent", "TodoWrite", "TaskCreate", "TaskGet", "TaskList", "TaskUpdate",
              "TaskStop"}
# The only grants, and only for one suite. `claude plugin eval` gives a grant to every case of a start, so cases with
# different grants never share one. It runs each shell command in a sandbox: no writing outside the working folder, no
# reading of the home folder, no network.
GRANT_SUITE, CALM = "calm", "Bash(calm *)"
GRANTS = ("Write", "Edit", CALM)
CALM_MODULES = "tests/catalog/node_modules"
CALM_SCRIPT = "@finos/calm-cli/dist/index.js"
CALM_FOLDER = ".calm-cli"  # in the copy of the plugin: the sandbox hides the home folder and other temporary files
BLOCKED = "Read-only file system"
KEPT = "*.architecture.json"  # what such a case writes, kept with the results
CASE_FIELDS = {"description": str, "expected_outcome": str, "tags": list, "max_turns": int, "timeout_seconds": int,
               "allowed_tools": list, "disallowed_tools": list}
REFUSED_FIELDS = {"runs": "The runner sets the number of runs, with --repeat.",
                  "model": "The runner sets the model, with --model.",
                  "name": "The name of a case is its folder.",
                  "plugins": "The plugin under test is always Archtopia."}
GRADER_FIELDS = {  # per type: required fields, then optional ones
    "regex": ({"pattern": str}, {"flags": str, "match": str, "target": (str, dict)}),
    "tool_used": ({"tool": str}, {"input_match": str, "min": int, "max": int}),
    "tool_order": ({"before": (str, dict), "after": (str, dict)}, {}),
    "file_exists": ({"path": str}, {"exists": bool}),
    "llm": ({}, {"criteria": str, "focus": (str, dict)}),
    "baseline": ({"baseline_file": str}, {"criteria": str}),
}
PAID = {"llm", "baseline"}
LOOK_AT = {"last_message", "trace", "files", "mock_calls"}


CASE_YAML = """schema_version: "1.1"
name: {name}
context:
  scaffold_script: fixture.sh
"""


class Refused(Exception):
    """The request cannot be done. The message says why, and what to do."""


class Case(NamedTuple):
    folder: Path
    suite: str
    name: str
    category: str
    tags: list
    turns: int
    seconds: int
    paid: int  # number of graders that ask a judge model
    grants: tuple  # what the runner has to allow


# Reading. The files use a small part of YAML, so that this reader and the tool cannot understand them differently.

QUOTED = r"""'(?:[^']|'')*'|"(?:[^"\\]|\\["\\])*\""""
ITEM = rf"(?:{QUOTED}|[A-Za-z0-9_./-]+)"


def parse_scalar(text):
    if re.fullmatch(QUOTED, text):
        return text[1:-1].replace("''", "'") if text[0] == "'" else re.sub(r"\\(.)", r"\1", text[1:-1])
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if re.fullmatch(r"-?\d+\.\d+", text):
        return float(text)
    if text in ("true", "false"):
        return text == "true"
    if (not re.match(r"[A-Za-z0-9_./]", text) or re.search(r":(\s|$)|\s#", text)
            or text.lower() in ("true", "false", "yes", "no", "on", "off", "null")):
        raise ValueError(f"put quotes around {text!r}")
    return text


def parse_fields(text):
    """`key: value` lines. A key without a value is followed by lines with two spaces: one level, no more."""
    fields, inner = {}, None
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        found = re.fullmatch(r"(  )?([a-z_]+):(?: +(\S.*?))? *", line)
        if not found or (found[1] and (inner is None or not found[3])):
            raise ValueError(f"line {number} is not `key: value`")
        place = inner if found[1] else fields
        if found[2] in place:
            raise ValueError(f"line {number} repeats {found[2]!r}")
        try:
            if found[3] is None:
                value = {}
            elif re.fullmatch(rf"\[ *(?:{ITEM}(?: *, *{ITEM})*)? *\]", found[3]):
                value = [parse_scalar(item) for item in re.findall(ITEM, found[3][1:-1])]
            else:
                value = parse_scalar(found[3])
        except ValueError as error:
            raise ValueError(f"line {number}: {error}") from None
        place[found[2]] = value
        if not found[1]:
            inner = value if found[3] is None else None
    return fields


def read_front_matter(file):
    """The fields and the text below them."""
    found = re.fullmatch(r"---\n(.*?\n)---\n(.*)", file.read_text(encoding="utf-8"), re.S)
    if not found:
        raise ValueError("the file has to start with fields between two lines of ---")
    return parse_fields(found[1]), found[2].strip()


def load_suites(root):
    file = Path(root, EVALS, "suites.json")
    try:
        data = json.loads(file.read_text(encoding="utf-8"))
        assert set(data) == {"suites", "stacks", "patterns", "labels"}
        lists = [*data["suites"].values(), data["stacks"], data["patterns"], data["labels"]]
        assert all(isinstance(entry, str) for values in lists for entry in values)
        assert all(isinstance(values, list) for values in lists)
    except (OSError, ValueError, AssertionError, AttributeError, TypeError) as error:
        raise Refused(f"{EVALS}/suites.json is not usable. It holds suites, stacks, patterns and labels, "
                      f"each with lists of names. {error}") from None
    return data


def find_folders(root):
    """Folders that `claude plugin eval` would take as a case. What lies inside a case belongs to that case."""
    found, waiting = [], [Path(root, EVALS)]
    while waiting:
        folder = waiting.pop()
        if (folder / "prompt.md").is_file() or (folder / "case.yaml").is_file():
            found.append(folder)
        elif folder != Path(root, RESULTS):
            waiting += [child for child in folder.iterdir() if child.is_dir() and not child.is_symlink()]
    return sorted(found)


# Checking the case files.


def check_types(fields, allowed):
    for key, value in fields.items():
        if key in REFUSED_FIELDS and key not in allowed:
            yield f"{key!r} is not allowed. {REFUSED_FIELDS[key]}"
        elif key not in allowed:
            yield f"{key!r} is unknown here. Use one of: {', '.join(allowed)}."
        elif not isinstance(value, allowed[key]) or (allowed[key] is int and isinstance(value, bool)):
            yield f"{key!r} has the wrong kind of value: {value!r}."


def check_grader(file):
    fields, body = read_front_matter(file)
    kind = fields.get("type")
    if kind not in GRADER_FIELDS:
        yield f"'type' has to be one of: {', '.join(GRADER_FIELDS)}."
        return
    required, optional = GRADER_FIELDS[kind]
    wrong = list(check_types(fields, {"type": str, "weight": (int, float), "arm": str, **required, **optional}))
    wrong += [f"{key!r} is missing." for key in required if key not in fields]
    yield from wrong
    if wrong:
        return
    if fields.get("weight", 1) <= 0:
        yield "'weight' has to be above 0."
    if fields.get("arm", "both") not in ("both", "with-only"):
        yield "'arm' is either both or with-only."
    if kind in PAID and not (body or fields.get("criteria")):
        yield "The criteria for the judge are missing. Write them below the fields."
    if kind not in PAID and body:
        yield "Only a grader with a judge has text below its fields. Use a # comment between the fields."
    if kind == "baseline" and not (file.parent.parent / fields["baseline_file"]).is_file():
        yield f"{fields['baseline_file']!r} is not in the folder of the case."
    if fields.get("max", fields.get("min", 1)) < fields.get("min", 1):
        yield "No number of calls can pass, because 'max' is below 'min'. 'min' is 1 when it is not given."
    if not re.fullmatch(r"contains|not_contains|count:\d+", fields.get("match", "contains")):
        yield "'match' is contains, not_contains or count:N."
    if not re.fullmatch(r"[dgimsuvy]*", fields.get("flags", "")):
        yield "'flags' has to hold flags of JavaScript, such as i."
    look_at = fields.get("target", fields.get("focus", "trace"))
    if look_at not in LOOK_AT if isinstance(look_at, str) else set(look_at) != {"source", "path"}:
        yield f"'target' or 'focus' is one of {', '.join(sorted(LOOK_AT))}, or a file with 'source' and 'path'."
    steps = [fields[key] for key in ("before", "after") if isinstance(fields.get(key), dict)]
    if any(not set(step) <= {"tool", "input_match"} or "tool" not in step for step in steps):
        yield "'before' and 'after' name a tool, or hold 'tool' and 'input_match'."
    for pattern in [fields.get("pattern"), fields.get("input_match"), *(step.get("input_match") for step in steps)]:
        try:
            re.compile(pattern or "")
        except (re.error, TypeError) as error:
            yield f"The pattern {pattern!r} is not usable: {error}. Use what JavaScript and Python both read."


def read_case(root, folder, suites):
    """The case, or None, and the problems as (path, message)."""
    path = folder.relative_to(root).as_posix()
    suite, problems = folder.parent.relative_to(Path(root, EVALS)).as_posix(), []

    def attempt(file, check):
        try:
            problems.extend((f"{path}/{file}", message) for message in check())
        except (OSError, ValueError) as error:
            problems.append((f"{path}/{file}", f"Not usable: {error}. Correct it."))

    if suite not in suites["suites"]:
        problems.append((path, f"{suite!r} is not a suite of suites.json. A case lies directly in the folder of its "
                               "suite."))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name):
        problems.append((path, "Use lower-case letters, digits and single dashes for the name of the case."))

    fields = {}

    def check_prompt():
        found, prompt = read_front_matter(folder / "prompt.md")
        wrong = list(check_types(found, CASE_FIELDS))
        yield from wrong
        fields.update({} if wrong else found)
        if not prompt:
            yield "The request is missing. Write it below the fields."
        for key, limit in (("max_turns", MAX_TURNS), ("timeout_seconds", MAX_SECONDS)):
            if not wrong and not 1 <= found.get(key, 0) <= limit:
                yield f"{key!r} is required, from 1 to {limit}."
        categories = [tag for tag in fields.get("tags", []) if tag in CATEGORIES]
        if not wrong and len(categories) != 1:
            yield f"'tags' has to hold exactly one category, {', '.join(CATEGORIES)}, but holds {len(categories)}."
        skills = {skill: name for name, names in suites["suites"].items() for skill in names}
        known = {*CATEGORIES, *skills, *suites["stacks"], *suites["patterns"], *suites["labels"]}
        for tag in fields.get("tags", []):
            if tag not in known:
                yield f"The tag {tag!r} is unknown. Known tags stand in suites.json."
            elif tag in skills and tag not in suites["suites"].get(suite, [tag]):
                yield f"The tag {tag!r} belongs to another suite, {skills[tag]}. Move the case, or drop the tag."
        for tool in fields.get("allowed_tools", []):
            if tool in GRANTS and suite == GRANT_SUITE:
                continue
            if tool not in FREE_TOOLS:
                yield (f"The tool {tool!r} needs a grant. The runner gives only {', '.join(GRANTS)}, and only to the "
                       f"suite {GRANT_SUITE}.")

    attempt("prompt.md", check_prompt)
    if (folder / "case.yaml").exists():
        problems.append((f"{path}/case.yaml", "The runner writes this file. Put what the model works on into files/."))
    if (folder / FILES).exists() and not any(file.is_file() for file in (folder / FILES).rglob("*")):
        problems.append((f"{path}/{FILES}", "It holds no file. Add one, or remove the folder."))
    graders = sorted((folder / "graders").glob("*.md"))
    if not graders:
        problems.append((path, "The case has no grader. Add graders/<name>.md."))
    for grader in graders:
        attempt(f"graders/{grader.name}", lambda: check_grader(grader))
    if problems:
        return None, problems
    paid = sum(read_front_matter(grader)[0]["type"] in PAID for grader in graders)
    category = next(tag for tag in fields["tags"] if tag in CATEGORIES)
    grants = tuple(tool for tool in GRANTS if tool in fields.get("allowed_tools", []))
    return Case(folder, suite, folder.name, category, fields["tags"], fields["max_turns"], fields["timeout_seconds"],
                paid, grants), []


def check_suites(root, suites):
    path, skills = f"{EVALS}/suites.json", [skill for names in suites["suites"].values() for skill in names]
    for skill in sorted({skill for skill in skills if skill.startswith("arch-") and skills.count(skill) > 1}):
        yield path, f"The specialist {skill!r} stands in more than one suite. Keep one."
    for place in (f"{PLUGIN}/skills", SPECIALISTS):
        for folder in sorted(Path(root, place).glob("*")):
            if folder.is_dir() and folder.name not in skills:
                yield path, f"{folder.name!r} is in the plugin, but in no suite. Add it to one."
    names = [*CATEGORIES, *set(skills), *suites["stacks"], *suites["patterns"], *suites["labels"]]
    for name in sorted({name for name in names if names.count(name) > 1}):
        yield path, f"{name!r} is used for two things, so it cannot be a tag. Rename one."


def load(root):
    """The suites, the good cases, and all problems."""
    suites = load_suites(root)
    cases, problems = [], list(check_suites(root, suites))
    for folder in find_folders(root):
        case, wrong = read_case(root, folder, suites)
        cases += [case] if case else []
        problems += wrong
    seen = {}
    for folder in find_folders(root):
        if seen.setdefault(folder.name, folder) != folder:
            problems.append((folder.relative_to(root).as_posix(),
                             f"There is another case with this name, in {seen[folder.name].parent.name}. Rename one."))
    return suites, cases, problems


def without_case(suites, cases):
    """What no case covers yet, by kind."""
    tags = {tag for case in cases for tag in case.tags}
    specialists = {skill for names in suites["suites"].values() for skill in names if skill.startswith("arch-")}
    kinds = {"specialists": specialists, "stacks": suites["stacks"], "pattern groups": suites["patterns"]}
    return {kind: sorted(set(names) - tags) for kind, names in kinds.items()}


def print_problems(problems):
    for path, message in problems:
        print(f"ERROR {path}: {message}")


def check(root, complete):
    suites, cases, problems = load(root)
    print_problems(problems)
    for case in cases:
        if case.paid:
            print(f"PAID {case.suite}/{case.name}: {case.paid} graders ask a judge model")
    missing = without_case(suites, cases)
    for kind, names in missing.items():
        if names:
            print(f"{'ERROR' if complete else 'NOTE'} {kind} without a case: {', '.join(names)}")
    print(f"{len(cases)} good cases, {len(problems)} errors")
    return 1 if problems or (complete and any(missing.values())) else 0


# Choosing and planning.


def changed_files(root, ref):
    """What differs from the common ancestor with `ref`, also when it is not in a commit yet."""
    def git(*args):
        result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        if result.returncode:
            raise Refused(f"Git cannot compare with {ref!r}: {result.stderr.decode(errors='replace').strip()}")
        return result.stdout.decode("utf-8", "surrogateescape")

    base = git("merge-base", "--end-of-options", ref, "HEAD").strip()
    return sorted({*git("diff", "--name-only", "--no-renames", "-z", base).split("\0"),
                   *git("ls-files", "-z", "--others", "--exclude-standard").split("\0")} - {""})


def changed_suites(files, suites):
    """The suites that belong to the files, and whether the plugin changed at all."""
    found = set()
    for file in files:
        skill = re.match(rf"{SPECIALISTS}/([^/]+)/", file) or re.match(rf"{PLUGIN}/skills/([^/]+)/", file)
        found |= {suite for suite, skills in suites["suites"].items()
                  if (skill and skill[1] in skills) or file.startswith(f"{EVALS}/{suite}/")}
    return found, any(file.startswith(PLUGIN + "/") for file in files)


def choose(root, options, suites, cases):
    for name, given, known in (("suite", options.suite, [*suites["suites"], "areas"]),
                               ("stack", options.stack, suites["stacks"]),
                               ("pattern", options.pattern, suites["patterns"]),
                               ("tag", options.tag, {tag for case in cases for tag in case.tags})):
        for value in given:
            if value not in known:
                raise Refused(f"--{name} {value} is unknown. Known: {', '.join(sorted(known))}.")
    for pattern in options.case:
        if not any(fnmatch.fnmatchcase(case.name, pattern) for case in cases):
            raise Refused(f"No case has the name {pattern}.")
    if options.category:
        cases = [case for case in cases if CATEGORIES.index(case.category) <= CATEGORIES.index(options.category)]
    if options.suite:
        cases = [case for case in cases if {case.suite, case.suite.split("/")[0]} & set(options.suite)]
    for tags in (options.stack, options.pattern, options.tag):
        if tags:
            cases = [case for case in cases if set(tags) & set(case.tags)]
    if options.case:
        cases = [case for case in cases if any(fnmatch.fnmatchcase(case.name, name) for name in options.case)]
    if options.changed:
        found, plugin = changed_suites(changed_files(root, options.changed), suites)
        print(f"Suites of the changed files: {', '.join(sorted(found)) or 'none'}"
              + (". The plugin changed, so its smoke cases belong to the choice" if plugin else ""))
        cases = [case for case in cases if case.suite in found or (plugin and case.category == "smoke")]
    if not cases:
        raise Refused("No case fits these filters, so there is nothing to run.")
    return cases


def print_plan(cases, options):
    """Print the plan and return the number of runs."""
    arms, models = 2 if options.with_without else 1, max(1, len(options.model))
    width = max(len(f"{case.suite}/{case.name}") for case in cases)
    for case in cases:
        print(f"{f'{case.suite}/{case.name}':{width}}  {case.category:10}  at most {case.turns} turns and "
              f"{case.seconds} s" + (f", {case.paid} paid graders" if case.paid else "")
              + (f", may use {', '.join(case.grants)}" if case.grants else ""))
    runs = len(cases) * options.repeat * arms * models
    judges = sum(case.paid for case in cases) * JUDGE_CALLS * options.repeat * arms * models
    print(f"\nRuns: {runs} ({len(cases)} cases x {options.repeat} repeats x {arms} arms x {models} models)")
    print(f"Judge calls on top: {judges}")
    print(f"Arms: {'with and without the plugin' if arms == 2 else 'only with the plugin'}")
    print(f"Models: {', '.join(options.model) or 'the default of Claude Code, because no --model is given'}")
    return runs


# Running.


def prepare(root, cases, place):
    """Copy the plugin and the chosen cases, and nothing else, to a new folder."""
    plugin = Path(place, "archtopia")
    shutil.copytree(Path(root, PLUGIN), plugin)
    for case in cases:
        copy = plugin / "evals" / case.suite / case.name
        shutil.copytree(case.folder, copy)
        if (copy / FILES).is_dir():
            # The tool fills the working folder only through a script. A folder in add_dirs can be read, but a model
            # does not notice it. Cases bring no scripts of their own: this is the only one that runs.
            for name, text in (("case.yaml", CASE_YAML.format(name=case.name)),
                               ("fixture.sh", f"cp -R {shlex.quote((copy / FILES).as_posix() + '/.')} .\n")):
                (copy / name).write_text(text, encoding="utf-8", newline="\n")
    return plugin


def check_grants(root, cases, options):
    """Refuse before the first run what would only fail in it and still count."""
    if any(CALM in case.grants for case in cases):
        if options.with_without:
            raise Refused("Cases that call the CALM CLI cannot run with --with-without: without the plugin, the sandbox "
                          "hides the CLI too. Leave these cases out, or leave out the option.")
        if os.name == "nt":
            raise Refused("Cases that call the CALM CLI need a sandbox, and Windows has none. Use WSL2.")
        missing = [name for name in ("bwrap", "socat") if sys.platform == "linux" and not shutil.which(name)]
        if missing:
            raise Refused(f"Cases that call the CALM CLI need a sandbox. Install {' and '.join(missing)} "
                          "(packages bubblewrap and socat).")
        if not Path(root, CALM_MODULES, CALM_SCRIPT).is_file():
            raise Refused("The CALM CLI is not there. Run: npm ci --prefix tests/catalog")
        if not shutil.which("node"):
            raise Refused("The CALM CLI needs Node.js, and `node` was not found.")


def provide_calm(root, plugin):
    """Put the CALM CLI and Node.js into the temporary copy of the plugin. Returns the folder of the command `calm`."""
    folder = plugin / CALM_FOLDER
    # Without the links in .bin: the sandbox hides every file of a plugin that a link points to.
    shutil.copytree(Path(root, CALM_MODULES), folder / "node_modules", ignore=shutil.ignore_patterns(".bin"))
    shutil.copy2(Path(shutil.which("node")).resolve(), folder / "node")
    programs = folder / "bin"
    programs.mkdir()
    calm = programs / "calm"
    calm.write_text(f"#!/bin/sh\nexec {shlex.quote(str(folder / 'node'))} "
                    f"{shlex.quote(str(folder / 'node_modules' / CALM_SCRIPT))} \"$@\"\n", encoding="utf-8")
    calm.chmod(0o755)
    return programs


def start(command, place, programs=None):
    """Run the command to its end and return its exit code. It never outlives this function."""
    scratch = Path(place, "t")
    scratch.mkdir(exist_ok=True)
    # The tool keeps its sandboxes in the folder for temporary files, so they disappear with ours.
    env = {**os.environ, **dict.fromkeys(("TMPDIR", "TMP", "TEMP"), str(scratch))}
    if programs:
        env["PATH"] = os.pathsep.join([str(programs), env.get("PATH", os.defpath)])
    process = subprocess.Popen(command, cwd=place, env=env)
    try:
        try:
            return process.wait()
        except KeyboardInterrupt:  # the terminal sends Ctrl+C to claude as well
            print("\nStopping. Claude may still write what it has. Press Ctrl+C again to end at once.", flush=True)
            process.wait(STOP_SECONDS)
            return 130
    except (KeyboardInterrupt, subprocess.TimeoutExpired):
        return 130
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def read_usage(run, keep):
    """Tokens, time and estimate of one run, from its transcript, which is kept. None stands for unknown."""
    usage = {"in": None, "cached": None, "out": None, "seconds": None, "usd": run.get("costUsd")}
    try:
        trace = Path(run["tracePath"])
        lines = trace.read_text(encoding="utf-8").splitlines()
        shutil.copyfile(trace, keep)
        last = next(entry for entry in map(json.loads, reversed(lines)) if entry.get("type") == "result")
        # By model, with subagents and helper calls. The plain "usage" counts only the main conversation.
        parts = list((last.get("modelUsage") or {}).values())
        names = ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens", "outputTokens")
        if not parts:
            parts = [last["usage"]]
            names = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
        new, written, cached, out = (sum(part.get(name) or 0 for part in parts) for name in names)
        usage.update({"in": new + written + cached, "cached": cached, "out": out})
        usage["seconds"] = last["duration_ms"] / 1000
        usage["usd"] = last.get("total_cost_usd", usage["usd"])
    except (KeyError, OSError, StopIteration, TypeError, ValueError, AttributeError):
        pass  # the format of a transcript is not documented, so what is missing stays unknown
    return usage


def show(value, form):
    return "unknown" if value is None else format(value, form)


def show_usage(usages):
    total = {key: None if any(usage[key] is None for usage in usages) else sum(usage[key] for usage in usages)
             for key in ("in", "cached", "out", "seconds", "usd")}
    return (f"tokens in {show(total['in'], ',')} (from cache {show(total['cached'], ',')}), "
            f"out {show(total['out'], ',')}; {show(total['seconds'], '.0f')} s; "
            f"list-price estimate ${show(total['usd'], '.2f')}")


def summarize(folder, planned):
    """Print one line per case and arm from the result file."""
    try:
        result = json.loads((folder / "aggregate-result.json").read_text(encoding="utf-8"))
        cases = result["cases"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"No usable result file: {error!r}")
        return
    everything = []
    for case in cases:
        scores = case.get("aggregates") or {}
        score = scores.get("score")
        for arm, runs in sorted((case.get("arms") or {}).items(), key=lambda item: item[0] != "with"):
            usages = [read_usage(run, folder / f"trace-{case.get('name')}-{arm}-{number}.jsonl")
                      for number, run in enumerate(runs, 1)]
            everything += usages
            passed = "passed" if score == 1 else f"FAILED (score {score})"
            print(f"{case.get('name')}, {arm} the plugin: {passed if arm == 'with' else 'for comparison'}; "
                  + show_usage(usages))
            for run in runs:
                if run.get("error"):
                    print(f"  error: {run['error']}")
        if scores.get("delta") is not None:
            print(f"  score with minus without the plugin: {scores['delta']:+.2f}")
    if everything:
        print(f"All {len(everything)} runs of {planned} planned: {show_usage(everything)}")
    if result.get("partial"):
        print(f"PARTIAL: {result.get('partialReason')}. Not every run took place.")


def shell_was_blocked(folder):
    """In some containers the sandbox lets no shell command write. Then each one ends with an error, `calm` too."""
    return any(BLOCKED in trace.read_text(encoding="utf-8", errors="replace") for trace in folder.glob("trace-*.jsonl"))


def keep_files(place, folder):
    """Copy the files that the model wrote. They would disappear with the temporary folder."""
    scratch = Path(place, "t")
    for file in sorted(scratch.rglob(KEPT)):
        if file.is_file() and not file.is_symlink():
            copy = folder / "files" / file.relative_to(scratch)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, copy)


def execute(root, cases, options, runs):
    claude = shutil.which("claude")
    if not claude:
        raise Refused("The command `claude` was not found. Install Claude Code and sign in.")
    check_grants(root, cases, options)
    models = options.model or [None]
    groups = [[case for case in cases if case.grants == grants]
              for grants in sorted({case.grants for case in cases})]
    results = Path(root, RESULTS, datetime.now().strftime("%Y-%m-%dT%H-%M-%S-%f"))
    code = 0
    for number, (model, group) in enumerate(((model, group) for model in models for group in groups), 1):
        with tempfile.TemporaryDirectory(prefix="archtopia-", ignore_cleanup_errors=True) as place:
            place = Path(place).resolve()
            plugin = prepare(root, group, place)
            programs = provide_calm(root, plugin) if CALM in group[0].grants else None
            folder = results / str(number)
            folder.mkdir(parents=True)
            command = [claude, "plugin", "eval", str(plugin), "--runs", str(options.repeat),
                       "--ablation", "with-without" if options.with_without else "none",
                       "--no-publish", "--trust-plugin", "--keep-temp", "--output-dir", str(folder)]
            command += ["--scaffold"] if any((case.folder / FILES).is_dir() for case in group) else []
            command += ["--model", model] if model else []
            command += ["--judge-model", options.judge_model] if options.judge_model else []
            command += ["--allow-tools", *group[0].grants] if group[0].grants else []
            print(f"\nStarting: {subprocess.list2cmdline(command)}", flush=True)
            ended = start(command, place, programs)
            print(f"\nResult{f' for {model}' if model else ''}, exit code {ended}")
            summarize(folder, runs * len(group) // len(cases) // len(models))
            if group[0].grants:
                keep_files(place, folder)
            if CALM in group[0].grants and shell_was_blocked(folder):
                print(f"DOES NOT COUNT: a shell command ended with {BLOCKED!r}, so `calm` could not end with exit code 0. "
                      "Run these cases on another machine.")
                ended = 2
            print(f"Raw result: {folder}")
            code = code or ended
        if place.exists():
            print(f"Could not remove all temporary files. Delete {place}")
        if ended not in (0, 1):  # partial, interrupted or worse: do not start the next one
            break
    return code


def parse(arguments):
    def positive(text):
        if not text.isdecimal() or int(text) < 1:
            raise argparse.ArgumentTypeError("has to be a whole number above 0")
        return int(text)

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                     allow_abbrev=False)
    parser.add_argument("--category", choices=CATEGORIES, help="this level and the ones before it")
    for name, text in (("suite", "a suite of suites.json, or areas for all of them"), ("stack", "a stack tag"),
                       ("pattern", "a pattern group tag"), ("tag", "any other tag"), ("case", "a name, * allowed")):
        parser.add_argument(f"--{name}", action="append", default=[], help=text)
    parser.add_argument("--changed", metavar="REF", help="suites of the files that differ from this Git revision")
    parser.add_argument("--repeat", type=positive, default=1, help="runs per case, arm and model; default 1")
    parser.add_argument("--with-without", action="store_true", help="run each case also without the plugin")
    parser.add_argument("--model", action="append", default=[], help="give it again for one more model")
    parser.add_argument("--judge-model", help="model for the paid graders")
    parser.add_argument("--allow", type=positive, metavar="RUNS",
                        help="start, if the plan needs at most this many runs")
    return parser.parse_args(arguments)


def main(arguments, root=ROOT):
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        if arguments[:1] == ["check"]:
            if arguments[1:] not in ([], ["--complete"]):
                raise Refused("Use `check`, or `check --complete` to make missing cases an error.")
            return check(root, complete=len(arguments) > 1)
        options = parse(arguments)
        suites, cases, problems = load(root)
        if problems:
            print_problems(problems)
            raise Refused("Correct the case files first.")
        cases = choose(root, options, suites, cases)
        runs = print_plan(cases, options)
        if options.allow is None:
            print(f"\nThis is only the plan. Nothing ran. To run it, add: --allow {runs}")
            return 0
        if runs > options.allow:
            raise Refused(f"The plan needs {runs} runs, but only {options.allow} are allowed. Nothing ran.")
        return execute(root, cases, options, runs)
    except Refused as error:
        print(f"REFUSED {error}")
        return 1


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))  # so that the temporary folder is removed then too
    sys.exit(main(sys.argv[1:]))
