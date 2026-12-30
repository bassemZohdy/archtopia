# Optional tools: evaluation and decision math

Three scripts for people who want a computed result instead of a count made by a model. They are optional ([ADR-0006](../../docs/adr/0006-python-for-optional-tools-and-ci.md)): the skills work without them, never need them and never install them.

| Script | What it does |
| --- | --- |
| `evaluate_project.py` | Scores a project in the DAP record format and checks the readiness gates |
| `project_manifest.py` | Lists the assessed files with their SHA-256 hashes, and says whether an earlier report is stale |
| `decision_math.py` | Checks weights, totals, ranking and sensitivity cases in a decision document |

DAP is the name of the record format. The scripts only read the project. They judge the records, not whether the design is good or a statement in them is true.

## Install

You need Python 3.10 or later and a clone of this repository. Only `evaluate_project.py` needs a package, `jsonschema`. Install it in a virtual environment, from the top folder of the clone.

Linux and macOS:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tools/evaluate/requirements.txt
```

Windows, in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r tools\evaluate\requirements.txt
```

On Windows, write `.venv\Scripts\python` instead of `python` in the commands below.

## Evaluate a project

```sh
python tools/evaluate/evaluate_project.py path/to/architecture
```

The folder holds `architecture.md`, the record files and `process/`. `process/manifest.json` lists every file that counts. The report is JSON on standard output:

- `overall_score` and `metrics`: the score, and what was counted for it in each dimension.
- `gate`: whether each readiness gate is met, and what blocks.
- `findings`: every problem, in words.
- `input_manifest`: the hash of each file that was read.

`--config FILE` uses another configuration than `process/config.json`. That file then belongs to the assessed subject, so approvals and assessments made without it no longer fit.

To see a complete example, write one to a new folder and evaluate it:

```sh
python tests/evaluate/example_project.py ../dap-example
python tools/evaluate/evaluate_project.py ../dap-example
```

## List or compare the files

```sh
python tools/evaluate/evaluate_project.py path/to/architecture > report.json
python tools/evaluate/project_manifest.py path/to/architecture --compare report.json
```

With `--compare`, the field `stale` is `true` when an assessed file changed after the report. Keep the report outside the assessed files. Windows PowerShell 5.1 saves redirected output as UTF-16, which the script refuses: use PowerShell 7 or the Command Prompt there.

## Fill the hashes in the state record

```sh
python tools/evaluate/project_manifest.py path/to/architecture --record-hashes
```

The order matters, because the state record holds the other values:

1. When the owners of the requirements have confirmed them, copy `requirements_hash` to `before_hash` and `after_hash` under `stability`. If the requirements changed during the confirmation round, they are not stable yet.
2. Copy `subject_hash` from a report to the state record.
3. Run the command again, and copy `state_hash` last. Every later change to the state needs a new one.

## Check a decision document

```sh
python tools/evaluate/decision_math.py path/to/decision.md
```

The document needs exactly one JSON block with `scored_criteria`. The script checks the arithmetic, not the evidence behind the scores.

## Exit codes

| Code | `evaluate_project.py` | `project_manifest.py` | `decision_math.py` |
| --- | --- | --- | --- |
| 0 | Ready: every gate is met | Done. Read `stale` in the output | The arithmetic is right |
| 1 | Assessed but blocked, or not assessable | Not used | A document has errors or cannot be read |
| 2 | Could not run, for example without `jsonschema` | Could not run | Wrong arguments |

Missing or broken project files also give a report and code 1. Then `assessable` is `false`, there is no score, and `findings` names the reason.

## What a result means

- A report from `evaluate_project.py` replaces a count made by a model. If the two differ, say so.
- Only this tool may call a baseline "ready", and only with exit code 0.
- Hashes come only from the tool. Never let a model fill in a hash, and never write one by hand. Copy `subject_hash` from a report into an assessment or an approval only after somebody has assessed or approved exactly that version.
- Assessments without the current `subject_hash` count as `unknown`. Records written by the skills leave the hash fields empty, so their first report has a low score.
- The scripts write nothing into a project. [Fill the hashes in `process/state.json`](#fill-the-hashes-in-the-state-record) yourself; without them the gates `structural_integrity` and `convergence` stay closed.
- Hashes cover the exact bytes, so another line ending is a change. Only `architecture.md` is compared without its generated appendix and without spaces and empty lines at its end.

## Data

- `data/criteria-catalog.json` is the rubric that the tool counts with. It is the tool's own. The readable list of criteria in the skill `architecture-readiness` is written from it.
- `data/project-schema.json` is the format of the records. It belongs to the plugin, in `framework/` of the skill `architecture-design`. The tool reads it there when the file exists, and uses the copy here until then.

Both files count towards the hashes. A change to one of them makes earlier reports stale and earlier approvals invalid.

## Where the files come from

From [arch-skills](https://github.com/bassemZohdy/arch-skills) at commit `2a62d93`. The calculation is unchanged. `--record-hashes` is new: it prints what `dap_checkpoint.py` used to write.

| Here | In arch-skills |
| --- | --- |
| `evaluate_project.py` | `scripts/dap_validate.py` |
| `project_manifest.py` | `scripts/dap_manifest.py` |
| `decision_math.py` | `skills/arch-decision/scripts/validate_math.py` |
| `dap/hashing.py` | Two functions of `scripts/dap/persistence.py` |
| `dap/contracts.py`, `graph.py`, `scoring.py`, `snapshot.py` | The same names in `scripts/dap/` |
| `data/` | `framework/` |

The scripts that wrote files into a project (`dap_checkpoint.py`, `dap_publish.py`, `dap_rtm.py`) were not moved.

The tests are in `tests/evaluate/`. Run them with `python -m unittest discover -s tests/evaluate`.
