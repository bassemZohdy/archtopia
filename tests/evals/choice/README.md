# Suite `choice`

Which of the three public skills does a request reach, or none? Three smoke cases also show that each skill loads and finds the shared library. No case here needs a judge model.

The ten cases of the usage trial (TST-11): three smoke cases, five plain requests and two that need no skill. They ran on 2026-12-30, five of them twice, and all passed ([report](../../../docs/audits/usage-trial.md)). The other 22 cases ran for the first time on 2026-12-31 ([log](../../../docs/audits/runs.md)). This command lists the ten and runs nothing:

```bash
python tools/run_evals.py --tag usage-trial
```

## What a pass means

| Case | Passes when |
| --- | --- |
| A skill is expected | That skill was called, and neither of the other two |
| No skill is needed | None of the three was called. A built-in skill of the app does not count |
| Smoke | The named skill was called, and the answer holds words that stand only in the last line of one library file |

- The tag with the name of a skill says which one is expected. No such tag means none.
- Only the choice is graded, not the answer. So the turns are few. A run that ends at this limit carries an error. None of the 15 runs in the usage trial reached it, so whether such a run can still pass is unknown.
- These graders look for the `Skill` tool. In a run with and without the plugin they are scored only while no other kind of grader stands beside them, and `arm: both` on one of them would hide a miss. So keep them as they are.

## Smoke cases after the placeholders

The requests and the check for the skill stay useful. The words in each `graders/marker.md` do not: they come from the placeholder files. When one of these files gets its real text (ENT-2, CAT-2, ENT-3), put words of its new last line into the grader. They have to stand nowhere else in the plugin. A test in `tests/run_evals/` fails until that is done.

| Case | File in `architecture-design` |
| --- | --- |
| `smoke-design` | `references/orchestration-playbook.md` |
| `smoke-readiness` | `framework/records.md` |
| `smoke-review` | `catalog/index.md` |

## The old requests

They come from [arch-skills](https://github.com/bassemZohdy/arch-skills/tree/2a62d93), with the new names: `arch-orchestrator` is now `architecture-design`, `arch-review` is `architecture-review`, and `arch-evaluate` is `architecture-readiness`.

| Tag | Requests | Recorded result | Trial |
| --- | --- | --- | --- |
| `old-plain` | 6 plain requests, twice on each of 3 models | 24 of 36 runs | [Skill choice](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/docs/audits/2026-12-26-skill-choice-program-trial.md), with the description that was then proposed |
| `old-review` | 7 requests for a review, twice on each of 3 models | 19 of 42 runs | [Review description](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/docs/audits/2026-12-26-arch-review-description-trial.md), with the new description |

`old-ten-times-users` belongs to both. Compare shares, per model where possible: the small model reached no review request at all, so a result on one model says little about these totals.

What differs from the old runs:

- **Wording.** Six of the seven review requests are known only by their short names in the report. These cases are written from those names: `old-what-could-go-wrong`, `old-good-plan`, `old-before-sign-off`, `old-payment-provider-down`, `old-service-built-sensibly` and `old-customer-data`. All other old requests are copied word for word from the two test files.
- **Files.** The old example files were not kept. The ones here are new and similar, and they lie in the working folder of the model.
- **Counting.** The old runs stopped at the first skill, and only that one counted. Here a second skill of ours is a failure too.
- **Program.** Another version, and a limit of turns.

The other old cases: three in the words of the old descriptions, two for single specialists (`old-employee-directory`, `old-threat-model`), which now go to `architecture-design`, and three that need no skill. The first trial of 2026-12-25 used more requests, but its report does not hold their wording, so they are not here.

## The new requests

They are in a user's own words. Existing code goes to `architecture-design` at every stage: `new-finished-code`, `new-half-built-code` and `new-barely-started-code`. `new-house-plan` is about a real house, because the name Archtopia also sounds like that.
