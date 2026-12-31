# Contributing

Archtopia is under construction. The [plan](docs/plans/PLAN.md) is final, and the open work is in [TODO.md](TODO.md).

## Layout in brief

| Folder | Holds |
| --- | --- |
| `plugins/archtopia/` | The product: skills and catalog. What is edited there is what ships |
| `tools/`, `tests/` | Checks, the runner for test cases, optional helpers and the test cases. The index generator comes with the catalog |
| `examples/` | Requests with input files, and what a good answer contains |
| `docs/` | Plan, studies, decision records, audits |
| `site/` | The page for archtopia.dev |

The [full layout](docs/plans/PLAN.md#2-target-layout) is in the plan.

## Propose a change

1. Open an [issue](https://github.com/bassemZohdy/archtopia/issues) first. Say what is wrong or missing, and for whom. Report vulnerabilities as [SECURITY.md](SECURITY.md) says.
2. For a planned task, take one work package from [TODO.md](TODO.md). One package is one branch and one pull request, and it changes only the files that it lists.
3. Run the checks from the top folder: `python tools/check_package.py` and `python tests/package/run_folders.py`. They need Python 3.10 or later and no model. The second one installs one Python package with pip, so use a virtual environment; `--no-install` skips that.
4. In the pull request, say what changed, what you checked and what is still open.

A change to a decision needs a new [decision record](docs/adr/). An accepted record is not rewritten.

## Content rules

- The plugin folder holds text, JSON and one icon only: no scripts, no hooks, no package launchers and no install commands for the agent to run.
- The skills must work without Python, Node or the CALM command line tool.
- Files are UTF-8 with LF line endings. Do not add a `.gitattributes`.
- The catalog indexes will be generated from the JSON files. Today they are placeholders. Do not edit generated ones by hand.
- IDs of controls and patterns are never reused.
- Name a source for a fact, or say that there is none.
- No credentials or personal data, also not in examples.

[AGENTS.md](AGENTS.md) has the detailed rules for coding agents. They are useful for people too.

Contributions are published under the [MIT license](LICENSE).
