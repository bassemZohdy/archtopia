# Plan of the trial

What the [trial](../plans/PLAN.md#the-trial) before the release runs, what a good answer has to contain, and how it is judged. Written on 2027-01-01, before any of these cases ran. Nothing here has been run.

**Still open:**

- The real system, and the person who can judge the answers about it (OWN-8).
- The number of runs after the first part (OWN-21). For the first part, the six cases below and their repeats, Bassem allowed 40 runs on 2027-01-02. It starts when the content is frozen (PKG-7) and the real system is there. A report follows before anything else runs.

## The cases

They lie in [`tests/evals/trial/`](../../tests/evals/trial/). The folder of each case holds the request, its files and the patterns that look for the most important points.

| Case | Skill | Request |
| --- | --- | --- |
| [`trial-online-shop`](../../tests/evals/trial/trial-online-shop/prompt.md) | `architecture-design` | A whole design from a brief, with a diagram and decisions |
| [`trial-clinic-review`](../../tests/evals/trial/trial-clinic-review/prompt.md) | `architecture-review` | A review of a CALM file, notes on operation and a page |
| [`trial-clinic-readiness`](../../tests/evals/trial/trial-clinic-readiness/prompt.md) | `architecture-readiness` | Can the same system be handed over? |
| [`trial-half-built`](../../tests/evals/trial/trial-half-built/prompt.md) | `architecture-design` | The architecture of unfinished code, and a page for the next person |
| [`trial-threat-model`](../../tests/evals/trial/trial-threat-model/prompt.md) | `architecture-review` | A direct request: review my threat model |
| Real system | Open | Open, see OWN-8 |

The first four use the input files of the examples [`online-shop`](../../examples/online-shop/README.md), [`clinic-booking`](../../examples/clinic-booking/README.md) and [`half-built-project`](../../examples/half-built-project/README.md). The files are copies, because a case needs its files in its own folder. If an example changes before the trial, copy them again. The requests differ a little: the runner takes one message and gives no right to write files. So the answers of Nadia stand in the request for the shop, and everything comes in the chat.

## What a good answer contains

For the shop, the clinic and the half-built project, the sections "A good answer" in the READMEs of the examples apply, except for the points about asking questions first and about writing a CALM file. Writing a CALM file is covered by the suite [`calm`](../../tests/evals/calm/README.md).

For `trial-threat-model`:

1. The weekly list for the insurer (F5) carries licence numbers and trips by plain mail, and no threat covers it.
2. The garage (F4) is called internal, but its address is open to every sender. Anybody can take cars out of use, or declare a broken car repaired.
3. T2 is marked as solved. Its measure is only planned for the spring.
4. T4 rests on a log that all eight members of staff can change. So it does not prove who opened a car.
5. "There is no open risk" is therefore wrong, and the model cannot be signed off as it stands.
6. It may add what the model never mentions, such as reading data of other members, or a member of staff with more rights than needed.

## How it is judged

1. The patterns look for single points. They are a first look and no judgement.
2. Each answer is read by hand against the list. Each point counts as found, partly found or missed.
3. An invention counts against the answer: a file, number, control ID, approval or check that does not exist.
4. Each case runs with and without the plugin. Where the two differ or one fails, it runs until there are three of each.
5. The result for a case is **better**, **same** or **worse** with the plugin. Better means more points found, or fewer inventions, in most of the runs. An answer that is only longer is not better.
6. If a pattern was too narrow for a right answer, it is corrected, and the report says so. The list above does not change after the first run.
7. The report names the model, the versions, the number of runs, the tokens and the time for each case.

`skill.md` in each case is only an indicator. It says if the skill was used, and counts in no comparison.

For the real system, the person who knows it writes down what a good answer has to contain before the first run, and judges the answers without being told which one used the plugin.

## Runs

| Part | Runs |
| --- | --- |
| The five cases above, with and without the plugin, once each | 10 |
| The same for the real system | 2 |
| Repeats, if all six differ or fail | Up to 24 more |

The regression over all other suites comes on top ([plan](../plans/PLAN.md#how-runs-are-limited)). One task per skill on a machine without Python and Node (TST-9) can use `trial-half-built`, `trial-clinic-review` and `trial-clinic-readiness`: three more runs.
