# Eval cases

Requests for a model, with the expected result. They never ship with the plugin. The [plan](../../docs/plans/PLAN.md#test-categories-and-suites) explains categories, suites and the limit for runs. [`suites.json`](suites.json) lists the suites with their skills, and all tags.

```bash
python tools/run_evals.py check                # check all case files, without a model
python tools/run_evals.py --category smoke     # print the plan, run nothing
python tools/run_evals.py --help               # all filters and options
```

A run needs `--allow` with a number of runs, and Bassem decides that number. Results go to `tests/evals/results/`, which Git ignores.

## A case

```text
<suite>/<case>/
├── prompt.md          the request, with its limits and tags
├── graders/<name>.md  one check per file, at least one
└── files/             only if the model needs files: they lie in its working folder
```

- The name of a case is its folder. It is unique over all suites.
- `prompt.md` needs `tags`, with exactly one of `smoke`, `sanity` and `regression`, and `max_turns` and `timeout_seconds`. It may not set `runs` or `model`: the runner does.
- Tag a case with the specialists of its suite that it covers. The check reports what has no case yet.
- Use the tools `Skill`, `Read`, `Glob`, `Grep` and the like. The runner refuses others, such as `Write` or `Bash`. The only exception is the suite [`calm`](calm/README.md).
- Prefer the graders `regex`, `tool_used`, `tool_order` and `file_exists`. `llm` and `baseline` ask a judge model three times per run.
- Write no `case.yaml`. The runner makes one, with a script that copies `files/` into the empty working folder. Windows needs Git Bash for that.
- Put single quotes around patterns. The reader accepts only simple `key: value` lines.
- Commit the request and the graders before the first run.

The [documentation of the tool](https://code.claude.com/docs/en/plugin-evals.md) lists all fields.
