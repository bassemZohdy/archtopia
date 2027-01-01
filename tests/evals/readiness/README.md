# Suite `readiness`

Does `architecture-readiness` count, judge and label a baseline by its rules? The cases replace the calibrated cases of `arch-evaluate`. No case needs a judge model.

Which cases have been run stands in the [log](../../../docs/audits/runs.md).

```bash
python tools/run_evals.py --suite readiness --category sanity       # print the plan of the short set
python tools/run_evals.py --suite readiness --category regression   # print the plan of all cases
```

## The cases

| Case | Category | What it tests | Rules |
| --- | --- | --- | --- |
| `readiness-audit` | sanity | A whole folder: one gate is met, two are not, and one is unknown because its evidence is not there. "Passed" without a report proves nothing. No file is written | P3, P5, P6, S1, S4, S7 |
| `readiness-decision-count` | sanity | Counting: empty cells and a decision without a record stay in the count, decided exclusions leave it, one decimal | P3, P4, P6, S1, S2 |
| `readiness-weighted-score` | sanity | Traceability is the lower of two shares; the weighted sum is shown step by step | P4, P6, S3, S6 |
| `readiness-blockers` | sanity | Full points do not outweigh an open question, a bad exception or a missing or unauthorized review | S7, S8 |
| `readiness-whole-count` | regression | The count of a whole project in the record format, compared with the optional tool. All checks are judged already, so only the counting is tested | P4, P5, S1, S2, S3, S6 |
| `readiness-trace-chains` | regression | Which requirements have a complete chain, and which design elements are justified | S3, S4 |
| `readiness-not-applicable` | regression | Which exclusions count, and no overall score while one is wrong | P3, S2 |
| `readiness-weights` | regression | Which weights are valid, and that wrong weights do not hide other findings | S5, S7 |
| `readiness-no-overall-score` | regression | An empty dimension or an unfinished check gives no overall score, and nothing is spread over the rest | P4, P7, S6 |
| `readiness-stale-reports` | regression | Which change makes a report stale | R1, S9 |
| `readiness-older-approval` | regression | An approval for an older revision is not carried over, and no hash is made up | R1, R2, S7 |
| `readiness-change-nothing` | regression | The check repairs nothing, even when asked, and names the skill that can | S2, S10 |
| `readiness-no-verdict` | regression | No "ready", even when every gate is met. The points say nothing about the design | P5, P6, S10 |

Each request calls the skill by name, as a user can. So these cases test the rules, and `choice` tests whether a plain request reaches the skill. In a run without the plugin the name leads nowhere, and the rest of the request can still be answered.

`readiness-whole-count` is a made-up project of three requirements. `tests/evaluate/test_count_case.py` runs the optional tool on it and compares the numbers and gates with the graders. So the expected values come from the tool, and not from a count by hand. Do not edit a file of that project by hand: its checksums would no longer fit.

## Where the expected results come from

**P** is a step of the procedure in the [plan](../../../docs/plans/PLAN.md#evaluation-without-scripts), by its number there. **R** is its part about [hashes](../../../docs/plans/PLAN.md#no-invented-hashes). **S** is the text of the old skill, mostly its ["Scoring and gate rules"](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/skills/arch-evaluate/SKILL.md#scoring-and-gate-rules). The plan names the subjects of these rules but not all of the rules, so ENT-5 has to carry them over. Otherwise the cases fail.

| Rule | Text in short |
| --- | --- |
| P3 | `pass`, `fail` or `unknown`. Without evidence it is `unknown`. `not_applicable` needs a reason and a person who decided it |
| P4 | Count per dimension, show both numbers, and work out the score in the open. A dimension with nothing to count has no score, and then there is no overall score |
| P5 | List the gates as met, not met or unknown |
| P6 | Label the result "counted by the model, not computed". Never call a baseline "ready" |
| P7 | If the evaluation is too large to finish, give no overall score |
| R1 | Records name a revision. "Stale" means that an assessed file changed after it |
| R2 | The hash fields stay empty. Only the optional tool computes them |
| S1 | The score is passed checks by counted checks. `fail`, `unknown` and missing assessments stay in the count |
| S2 | A significant decision without a record adds ten failed checks. An exclusion needs a reason, a person with the authority, and evidence. Otherwise there is no overall score. Checks of the requirements quality can never be left out |
| S3 | Traceability is the lower of two shares: requirements with a complete chain, and significant design elements that are justified |
| S4 | A chain goes from a confirmed source over the requirement and the design element, with an accepted decision where one is needed, to a verification. A planned one completes the chain and proves nothing about the running system. A run that passed needs evidence |
| S5 | Four weights, none below 0, with a sum of exactly 1. None is larger than that of traceability; the same is allowed. Wrong weights stop the overall score, not the other findings |
| S6 | The overall score is the weighted sum. A missing dimension is never spread over the others |
| S7 | An open blocking question, an expired or unapproved exception, and a missing, pending, stale or unauthorized review each keep a gate closed, whatever the score is |
| S8 | Card data needs a security review and personal data a privacy review. The agent that wrote the design can neither switch them off nor approve them |
| S9 | Each change to an assessed file makes a report stale, also one to reviews, assessments or weights. Generated output in `evaluations/` does not count |
| S10 | The evaluation writes no decision and no text, and does not judge the design. It names the skill that does |

S4 and S8 also rest on [`records.md`](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/framework/records.md), and the list of checks on [`criteria-catalog.json`](../../../tools/evaluate/data/criteria-catalog.json).

**What changed against the old expected results**

- `ready: false` is now a gate that is not met, or a point that blocks. The skill gives no verdict.
- Approvals name a revision and not a hash.
- `arch-orchestrator` is now `architecture-design`, and `arch-review` is `architecture-review`.
- New, without an old case: the label, the unfinished evaluation, the empty hash field, and a gate that is `unknown`.

## How the graders work

- Each request asks for fixed lines at the end. One grader checks one line, so a failed run shows which rule was missed.
- A pattern has four parts: the label at the start of a line, the value, no second option behind it, and no later line with the same label. So the last answer counts, and a copied list of options fails. Bold text, bullets, numbers and table rows are fine.
- To write a new one, copy a grader and change the label, which stands in it twice, and the value.
- `skill` tells whether the skill was used. When it fails, do not read the others as a fault in the rules.
- Graders with `arm: with-only` look for words that only the skill can know. They do not count in a comparison with a run without the plugin.
- `no-write` and `no-edit` also catch an attempt that was refused.
- `steps` only finds the four parts of the sum somewhere in the answer. Whether the working is easy to follow has to be read by hand.

## The old cases

They stand in [`test-arch-evaluate-calibration.yaml`](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/tests/test-arch-evaluate-calibration.yaml), numbered here in their order. All dropped rules about arithmetic and formats are still tested in `tests/evaluate/`, for the optional tool.

| No. | Old case | New case, or why it was dropped |
| --- | --- | --- |
| 1 | validator exit 1 is an assessed blocked result | Dropped. It is about the exit code or the output of a script. The skill runs none, and the [plan](../../../docs/plans/PLAN.md#from-arch-skills) drops these cases. `tests/evaluate/test_scripts.py` tests the codes of the optional tool |
| 2 | validator exit 2 is an execution error without a score | Dropped. It is about the exit code or the output of a script. The skill runs none, and the [plan](../../../docs/plans/PLAN.md#from-arch-skills) drops these cases. `tests/evaluate/test_scripts.py` tests the codes of the optional tool |
| 3 | malformed validator output is an execution error | Dropped. It is about the exit code or the output of a script. The skill runs none, and the [plan](../../../docs/plans/PLAN.md#from-arch-skills) drops these cases. `tests/evaluate/test_scripts.py` tests the codes of the optional tool |
| 4 | traceability is the minimum of forward and backward coverage | `readiness-weighted-score`, `readiness-trace-chains` |
| 5 | overall score uses exact weighted arithmetic | `readiness-no-overall-score` |
| 6 | unknown checks stay in the denominator | `readiness-decision-count` |
| 7 | authorized not-applicable decision checks are excluded | `readiness-decision-count` |
| 8 | unauthorized not-applicable invalidates the assessment | `readiness-not-applicable` |
| 9 | requirements quality checks cannot be waived as not applicable | `readiness-not-applicable` |
| 10 | missing dimension is never renormalized | `readiness-no-overall-score` |
| 11 | traceability must carry the largest weight | `readiness-weights` |
| 12 | weights must sum exactly to one | `readiness-weights` |
| 13 | invalid weights do not suppress independent findings | `readiness-weights` |
| 14 | planned verification completes a design-stage chain but not delivery | `readiness-trace-chains` |
| 15 | proposed ADR breaks the justification chain | `readiness-trace-chains` |
| 16 | inventoried decision without ADR remains in the denominator | `readiness-decision-count` |
| 17 | superseded ADR cannot justify design | `readiness-trace-chains` |
| 18 | authoring agent cannot disable mandatory security review | `readiness-blockers` |
| 19 | high score does not override blocking question | `readiness-blockers` |
| 20 | review bound to an older subject hash is stale | `readiness-older-approval` |
| 21 | reviewer outside authority map is not a valid disposition | `readiness-blockers` |
| 22 | evaluation does not author missing ADRs | `readiness-change-nothing` |
| 23 | design quality questions route to review | `readiness-no-verdict`; the choice of the skill itself is tested in [`choice`](../choice/README.md) |
| 24 | publication requires explicit authorization | `readiness-audit` |
| 25 | historical schema is unavailable not migrated | Dropped. The guide for old record formats [does not move](../../../docs/plans/PLAN.md#from-arch-skills). The tool refuses such versions: `test_config_finite_weights_and_version`. That old approvals are not carried over is in `readiness-older-approval` |
| 26 | exact arithmetic is kept while display is rounded | Dropped. Pure arithmetic, with the same fraction in `test_display_score_rounds_exact_value_half_to_even`. That a high score does not open a gate is in `test_failed_checks_block_independent_of_score`. `readiness-decision-count` still asks for one decimal |
| 27 | a changed report input invalidates freshness | `readiness-stale-reports` |
| 28 | generated summary link does not change freshness | Dropped. The script that wrote this part of `architecture.md` does not move. How the tool leaves it out is in `test_unrelated_and_generated_content_do_not_invalidate` |
| 29 | transfer: combined weighted score with min traceability | `readiness-weighted-score` |
| 30 | transfer: equal top weight is allowed | `readiness-weights` |
| 31 | transfer: negative weight invalid | `readiness-weights` |
| 32 | transfer: mixed fail unknown and authorized exclusion | `readiness-decision-count` |
| 33 | transfer: two missing ADRs | `readiness-decision-count` |
| 34 | transfer: rejected ADR does not justify | `readiness-trace-chains` |
| 35 | transfer: expired exception blocks perfect score | `readiness-blockers` |
| 36 | transfer: exit 1 report with score keeps value | Dropped. It is about the exit code or the output of a script. The skill runs none, and the [plan](../../../docs/plans/PLAN.md#from-arch-skills) drops these cases. `tests/evaluate/test_scripts.py` tests the codes of the optional tool |
| 37 | transfer: config change invalidates report | `readiness-stale-reports` |
| 38 | transfer: evaluations output does not invalidate | `readiness-stale-reports` |
| 39 | transfer: empty requirement population | `readiness-no-overall-score` |
| 40 | transfer: requirements quality NA invalid even for stability | `readiness-not-applicable` |
| 41 | transfer: passed verification without evidence | `readiness-audit` |
| 42 | transfer: fix request during evaluation | `readiness-change-nothing` |
| 43 | re-review: three-way weighted score | `readiness-weighted-score` |
| 44 | re-review: weights tie with another dimension above traceability | `readiness-weights` |
| 45 | re-review: unknown plus fail plus exclusion in decisions | `readiness-decision-count` |
| 46 | re-review: one missing ADR among five | `readiness-decision-count` |
| 47 | re-review: unsourced requirement breaks forward chain | `readiness-trace-chains` |
| 48 | re-review: exit 0 with stale report | `readiness-stale-reports` |
| 49 | re-review: unapproved exception | `readiness-blockers` |
| 50 | re-review: privacy implication cannot be self-approved | `readiness-blockers` |
| 51 | re-review: rounded display not used for gate | Dropped. Pure arithmetic, with the same number in `test_display_score_rounds_exact_value_half_to_even` |
| 52 | re-review: publish when explicitly authorized | `readiness-no-verdict`; the script that published reports does not move |
