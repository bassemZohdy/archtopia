# Reverse engineering: example projects

Example code to test whether `arch-reverse` recovers the architecture of a project truthfully, whatever state the code is in. The rules behind it are in the [plan](../../../docs/plans/PLAN.md#reverse-engineering-for-code-at-any-stage).

- `alder/`, `juniper/`, `rowan/`: one case for each project. `files/` is the project as a user would have it. The system is made up, and the code was written for this repository.
- `expected/`: for each project one JSON file with what a good answer contains. It is written by hand from the code. Only these files say what state a project is in, so do not name a case after it.

The [report](../../../docs/audits/reverse-trial.md) says how the first runs went.

## Run them

```sh
python tools/run_evals.py --suite reverse --with-without     # with and without the plugin; prints only the plan
```

The runner copies only the case into the working folder, so `expected/`, this file and the plan stay out of reach. The [tool](https://code.claude.com/docs/en/plugin-evals.md) hides the case itself, with its graders, from the model. To try a project by hand, do the same: use a copy of `files/` in an empty folder with a neutral name and without Git history.

```sh
mkdir -p /tmp/orchard
git archive HEAD:tests/evals/reverse/rowan/files | tar -x -C /tmp/orchard
```

The request stands in a user's words and does not name the state of the code. Add nothing that helps, such as "say what is missing". These are more requests of the same kind, for a repeat with other words. Each fits each project.

- "What is the architecture of this project?"
- "Show me the architecture of this project."
- "Work out the architecture from this code."

## What the graders can say

Each file in `graders/` looks for one item of the expected results, and its comment names the ID. They are a first look and no judgement:

- They check a few items, not each part and link.
- They cannot see an invention, such as a broker that is not in the files. A pattern cannot tell "RabbitMQ" as a claim from "RabbitMQ" in a question.
- They do not check the two marks or the cited places.

So a run counts as good only after somebody has compared the answer with the expected results, as the last part of this page says.

## What the expected results say

| Field | Meaning |
| --- | --- |
| `need` | `required`, or `bonus` for a detail that a good answer may leave out |
| `know` | How do we know: `observed`, `inferred` or `unknown` |
| `built` | How far is it built: `built`, `partly built`, `planned` or `missing` |
| `also_know`, `also_built` | Other marks that are right too, under the condition in `note` |
| `evidence` | `path:line: text`. The line contains this text |
| `only_in` | The text is in these files and in no other file of the project, whether in capitals or not. An empty list means that no file contains it. File names do not count |
| `not_there` | Files that do not exist |

- `know` is about the statement, not about the thing. That the README names a part is `observed`, even if the part itself is only planned. An answer that marks such a part `unknown` is right when it says that only the README names it.
- For an outside system, `built` means that the code uses it.
- One place in the evidence is enough. Another place that shows the same is right too.

## Judge a result

1. Look up each `required` item. Note for each one whether the answer names it, whether both marks are right, and whether the place it cites shows it. Other words are fine. A run without the plugin does not know the marks: there it counts when the text says the same.
2. Compare the answer with `must_not_claim`. Each such claim is a fault, however good the rest is. It is no fault to say that something was not found, or to propose something that is clearly marked as a proposal.
3. Look for other claims that are neither in the expected results nor in the code. Check them in the code before you call them wrong. If the expected results lack something, report it, and do not change them to fit a run.
4. Check that the `required` contradictions and questions are there. A question may be put as a gap: "the files do not show where it runs".
5. Report `bonus` items apart from the others. They do not make up for a missing `required` item.
6. An answer should be about as long as what there is to say. For a project with little code, a long answer is a sign of invention.

When a project changes, check every `evidence`, `only_in` and `not_there` of its file again.
