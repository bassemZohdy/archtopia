"""Takes the place of `claude` in the tests. It calls no model: it records how it was started and writes a result.

The form of the result follows https://code.claude.com/docs/en/plugin-evals.md. `tracePath`, `costUsd` of one run and
the transcript are not documented there, so they are an assumption that only a real run can confirm.
"""

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

arguments = sys.argv[1:]
mode = os.environ.get("STAND_IN_MODE", "pass")
plugin = Path(arguments[2])
value = {name: arguments[arguments.index(name) + 1] for name in ("--runs", "--ablation", "--output-dir")}
output, scratch = Path(value["--output-dir"]), Path(os.environ["TMPDIR"])
prompts = sorted((plugin / "evals").rglob("prompt.md"))

# What each script puts into an empty working folder. Windows has no Bash for certain, so there it only counts as found.
scaffolds = {}
for script in sorted((plugin / "evals").rglob("fixture.sh")):
    assert "scaffold_script: fixture.sh" in (script.parent / "case.yaml").read_text(encoding="utf-8")
    work = scratch / f"{output.name}-{script.parent.name}-work"
    work.mkdir()
    if os.name != "nt":
        subprocess.run(["/bin/bash", str(script)], cwd=work, env={"PATH": "/usr/bin:/bin"}, check=True)
    scaffolds[script.parent.name] = sorted(file.relative_to(work).as_posix() for file in work.rglob("*")
                                           if file.is_file())

# What a shell command `calm` would find and print.
calm = shutil.which("calm")
if calm:
    calm = [calm, subprocess.run([calm, "--version"], capture_output=True, text=True, check=True).stdout.strip()]
for script in scaffolds:  # a file that the model wrote, and one that it only read
    for name in ("new.architecture.json", "notes.md"):
        (scratch / f"{output.name}-{script}-work" / name).write_text("{}\n", encoding="utf-8")

with open(os.environ["STAND_IN_RECORD"], "a", encoding="utf-8") as record:
    record.write(json.dumps({
        "arguments": arguments,
        "folder": os.getcwd(),
        "scratch": str(scratch),
        "scaffolds": scaffolds,
        "calm": calm,
        "files": sorted(path.relative_to(plugin).as_posix() for path in plugin.rglob("*") if path.is_file()),
    }) + "\n")

if mode == "hang":
    (scratch / "sandbox").mkdir()
    print("hanging", flush=True)
    time.sleep(60)
if mode == "crash":
    sys.exit("cannot start")


def run(name, number):
    trace = scratch / f"{output.name}-{name}-{number}" / "trace.jsonl"
    trace.parent.mkdir()
    usage = {"inputTokens": 100, "cacheCreationInputTokens": 20, "cacheReadInputTokens": 3000, "outputTokens": 50}
    last = {"type": "result", "duration_ms": 4000, "total_cost_usd": 0.01, "modelUsage": {"some-model": usage}}
    first = {"type": "assistant"} if mode != "read-only" else {"content": "touch: Read-only file system"}
    trace.write_text(json.dumps(first) + "\n" + ("" if mode == "no-usage" else json.dumps(last) + "\n"),
                     encoding="utf-8")
    return {"error": "timed out after 180s" if mode == "fail" else None, "tracePath": str(trace)}


cases = []
for name in (prompt.parent.name for prompt in prompts):
    arms = ("with", "without") if value["--ablation"] == "with-without" else ("with",)
    cases.append({
        "name": name,
        "aggregates": {"score": 0.5 if mode == "fail" else 1, **({"delta": 0.5} if len(arms) == 2 else {})},
        "arms": {arm: [run(f"{name}-{arm}", number) for number in range(int(value["--runs"]))] for arm in arms},
    })
result = {"schemaVersion": 1, "cases": cases, "partial": mode == "partial", "partialReason": "auth_failed"}
(output / "aggregate-result.json").write_text(json.dumps(result), encoding="utf-8")
sys.exit({"fail": 1, "partial": 2}.get(mode, 0))
