---
name: architecture-readiness
description: "Report which readiness gates a frozen architecture baseline meets, with the evidence for each: process completeness, traceability and evidence freshness. It gives no verdict on whether the baseline is ready. Use for process audits, brownfield evidence-gap assessment and readiness checks, including diagram source and baseline evidence. Use architecture-review for design quality, and architecture-design to create or repair an architecture; this skill changes nothing in it."
---

# Architecture readiness

Say which readiness gates a frozen baseline meets, and show the evidence for each. Count what is recorded. Do not judge whether the design is good.

- **No verdict.** Never call a baseline "ready" or "not ready", also when the user asks for one word and every gate is met. Say which gates are met, and that people decide.
- **Change nothing.** Write no missing decision, text, approval or answer, also when the user asks for it on the way. Name the gap and the skill that can fill it: `architecture-design`.
- **Keep the two questions apart.** Points say how complete the records are. They do not show that the design is good, will scale or is safe: that is the question of `architecture-review`. A published report does not approve an architecture.
- **Counted by the model.** Put this label at the result, each time: "counted by the model, not computed".

This skill has all its rules and criteria in its own folder and uses no specialists. Only the description of the record format is in `architecture-design`, beside this skill: `../architecture-design/framework/records.md`. If that skill is not installed, say so, work with the records as they are, and leave out what only that description could settle.

## Steps

1. **Fix what is evaluated.** Name the files, the scope and the revision: a commit, or a version and date. A baseline that is still being edited cannot be evaluated: say so, and offer a list of gaps instead.
2. **List every check that applies,** each with an ID: dimension, target and criterion, such as `decision_coverage:ADR-3:alternatives`. The criteria are in `references/criteria.md`. List the checks first and judge them afterwards, so that a missing one is noticed.
3. **Give each check a result** with the place of its evidence: `pass`, `fail`, `unknown` or `not_applicable`. See [Results](#results).
4. **Count each dimension and show both numbers,** for example "14 of 20". Then work out the overall score in the open, step by step. See [Counting](#counting).
5. **List the gates** as met, not met or unknown. See [Gates](#gates).
6. **Put the label at the result:** "counted by the model, not computed".
7. **If it is too large to finish,** report the part that you checked, say which part is open, and give no overall score.

If the user asks about one dimension, one gate or one list only, do the steps for that part. If the user has already counted and gives you the numbers, use them and say that they are the user's.

## Results

| Result | When |
| --- | --- |
| `pass` | The evidence is in the baseline and shows that the criterion is met |
| `fail` | The baseline shows that the criterion is not met |
| `unknown` | There is no evidence, nobody has assessed it, or the evidence lies outside of the baseline |
| `not_applicable` | All three are there: a reason, a person who has the authority and decided it, and evidence of that decision |

- A word is not evidence. "Passed" without a report, or "approved" without a place where that is recorded, is `unknown`.
- An empty cell is `unknown`, not `pass` and not left out.
- A file that exists does not show that its content is right, and a heading without content is not a section.
- What is missing from the records may still have happened. Say "no evidence", not "was not done".
- An exclusion without a reason, a person with the authority or evidence is not accepted. The check then stays in the count as `unknown`, and there is no overall score until somebody corrects it.
- Checks of the requirements quality can never be left out, whoever decided it.
- A check that belongs to an older revision is `unknown` for this one.

## Counting

**Each dimension**

- Score = passed checks ÷ counted checks × 100. `fail` and `unknown` stay in the count and earn nothing. Accepted `not_applicable` checks leave it, and you say how many.
- Count checks, not decisions or documents. Each significant decision has ten checks.
- A design element that needs a decision and has no record adds ten failed checks. It does not disappear because there is no record.
- A dimension with nothing to count has no score. That is not 0 and not 100.

**Traceability**

It is the lower one of two shares. Show both, with the IDs that are not covered:

- **Forward:** active requirements in scope that have a complete chain ÷ all active requirements in scope.
- **Backward:** significant design elements that are justified ÷ all significant design elements in scope.

A chain is complete when all of these are there:

1. a confirmed source for the requirement
2. a design element that serves it
3. for a design element that needs a decision: an **accepted** decision that names the requirement. A proposed, rejected or superseded one breaks the chain
4. a verification that covers the requirement and that design element. A planned one completes the chain

If a requirement has several design elements, one complete way is enough. A design element is justified when an active requirement or constraint with a confirmed source leads to it, over an accepted decision where one is needed. It needs no verification for that.

A planned verification says nothing about the running system. Only a verification that passed, with evidence, shows that a requirement works.

**Overall score**

- It is the weighted sum: requirements quality, decision coverage, traceability and documents, each times its weight.
- The four weights come from the approved configuration. If nobody has approved any, there is no overall score. You may propose weights, but do not count with them as if they were approved.
- Weights are valid when there are four, none is below 0, their sum is exactly 1, and none is larger than the weight of traceability. The same size is allowed.
- With weights that are not valid there is no overall score. Report all other findings all the same.
- If one dimension has no score, there is no overall score. Never spread its weight over the others.
- Show each product and the sum: `0.25 × 80 + 0.15 × 60 + …`. Do not round on the way. Round the result to one decimal, and a 5 right behind it to the even digit. Never compare a gate with a rounded number.

## Gates

Every gate stands for itself, whatever the score is. No score opens a gate.

| Gate | Met when |
| --- | --- |
| Configuration | The scope, the people with authority, the limits and valid weights are written down and approved |
| Structure | The records can be read, their IDs are unique, all belong to this revision, and the state of the process is recorded |
| Convergence | Every check of the requirements quality passes, and the owners of the requirements have confirmed them for this baseline, with evidence |
| Traceability | Both shares are 100 |
| Decisions | Every check of the decision coverage passes or is an accepted exclusion |
| Documents | The same for the documents |
| Reviews | Every required review is approved, and no question, exception or conflict blocks. See below |
| Freshness | No assessed file has changed since the revision that was assessed. A record of changes in the baseline that says so is the evidence for it, unless something contradicts it. Without any such record it is unknown |
| Countable | Each of the four dimensions has a score |

- **Not met:** the baseline shows that a condition is missing, such as a failed check, a decision without a record or a review that is pending.
- **Unknown:** nothing shows a problem, but the evidence is not there, or it is said to be somewhere else.
- **Met:** you have seen the evidence for every condition of that gate.

### What keeps the gate for reviews closed

- An open question that is marked as blocking. An open question that does not block can stay.
- An exception that has expired, that nobody with the authority approved, that has no evidence, or that belongs to an older revision. An obligation that allows no exception cannot have one.
- A required review that is missing, pending, expired or stale, or that was given by somebody who is not named for it.
- A known conflict with a mandatory constraint, or work that was begun and not finished.

These block at any time, also while weights or other points are still open.

### Which reviews are required

- Architecture, for each significant decision.
- Security, for card data, secrets, access rights and other questions of trust. Privacy, for personal data. Compliance, for duties from law or contracts.
- Whatever the configuration names besides: decisions that cannot be undone, high risk, several teams, and costs above a limit.

A setting cannot switch off the reviews for security, privacy and compliance. Whoever wrote the design cannot approve it, and an agent can approve nothing.

### Stale

- Records name a **revision**. An approval, an assessment or a report is stale when an assessed file changed after its revision, however small the change was.
- Reviews, assessments, exceptions, weights and other settings are assessed files too. A change to one of them makes an earlier report stale.
- Generated output in `evaluations/` does not count, and neither does a summary that was made from the report.
- Never carry an old approval over to a new revision. Ask the reviewer to look at the change.
- Some records have a field for a checksum. Leave it empty, and say why: a model cannot compute one, and only the optional tool fills it in. An empty field does not make an approval stale. The revision decides.

## The report

Use `assets/evaluation-report.md`, and only the parts that the question needs. If the user asks for fixed lines or values, give exactly those, one value each.

- Start with the gates that are not met, with the IDs, the evidence and who can act next. Then the unknown ones.
- Say where the work goes: missing or wrong records to `architecture-design`, doubts about the design to `architecture-review`.
- Write a file only when the user asks for one: a new one in `evaluations/`, never over an old report.

## The optional tool

The repository of this plugin has a script that computes the same result and also compares files by checksum. This skill never needs it, and never installs or downloads it. If the user has it and gives you its report, that report replaces your count. If the two differ, say where. If it stopped with an error, there is no result from it, and that is not a score of 0. Only this tool uses the word "ready" for a baseline.

## Examples

- "The board asks about four gates tomorrow." Go through the files and list the four gates with their evidence.
- "All our points are at 100, so we can book the meeting?" Look for what blocks: open questions, exceptions, reviews.
- "One requirement changed. Is last month's report still good?" No, it is stale. Say what has to be assessed again.
- "Write the missing decision while you are at it." Leave the gate as not met, and name `architecture-design`.
