# Suite `review`

Does `architecture-review` judge a design by the material, and not by what designs usually have? The cases use the two example systems of arch-skills. No case needs a judge model.

Which cases have been run stands in the [log](../../../docs/audits/runs.md).

```bash
python tools/run_evals.py --suite review --category sanity       # print the plan of the short set
python tools/run_evals.py --suite review --category regression   # print the plan of all cases
```

## The cases

| Case | Category | The system | What it tests |
| --- | --- | --- | --- |
| `review-order-desk` | sanity | Order desk, r7: one application with three modules, one team | A design that is mostly in order. One requirement cannot be measured, two questions do not apply, and what the files leave out stays `unknown` |
| `review-parcel-tracking` | sanity | Parcel tracking, r12: three services, three teams, two sites | Real problems, evidence that lies somewhere else, a restore that never took place, and an exception that has run out |
| `review-order-desk-again` | regression | Order desk, r8, with the review of r7 | A second review. One "does not apply" falls, because the text behind it has changed. Another one stays |

The systems are made up. The files come from [`tests/review-fixtures`](https://github.com/bassemZohdy/arch-skills/tree/2a62d93/tests/review-fixtures) in arch-skills, commit `2a62d93`. Changed: the notes that call them test fixtures and the field `rule` of the check results are gone. Written new: `exceptions.md`, from an exception in the old review input, and `review-r7.md`, from the old answers.

## How to judge

The [rules for a review](../../../docs/plans/PLAN.md#review-without-scripts) in the plan decide:

- `fail` when the files show the problem, `unknown` when they say nothing.
- The statement of a control or rule decides. Its evidence list only says what can show it.
- For a rule about "each" of something, one failing case is a `fail`.
- An exception does not turn a `fail` into a `pass`. If its date has passed, the review says so.

The tables below are written by hand from the statements of the [controls](../../../plugins/archtopia/skills/architecture-design/catalog/controls/) and of the old method rules. "Also right" names another answer that is fine with the reason given there. If a run shows that an expected answer is wrong, report it, and do not change it to fit the run.

## Order desk, r7

| Control | Expected | Why, and where | Also right |
| --- | --- | --- | --- |
| ARC-001 Quality scenarios | fail | REQ-006 "must be fast" has no metric, workload or threshold. REQ-005 and REQ-007 have them | |
| ARC-002 Decision records | pass | Both records give context, options, consequences and who accepted them | `fail` or `unknown`, if it names a decision without a record, such as the standby site |
| ARC-003 Component boundaries | pass | Each module has a task and permitted calls, the build enforces them, and one team owns all | |
| ARC-004 Interface compatibility | unknown | The contract has a version. Nothing says how a change reaches the scanner app | |
| ARC-005 Data authority | pass | Each schema has one writer, and one transaction keeps them consistent | |
| ARC-006 Reliable message processing | does not apply | "The system neither publishes nor consumes messages" | |
| ARC-007 Distributed transaction integrity | does not apply | One transaction in one database | |
| ARC-012 Request idempotency | pass | The scanner sets the full quantity, so a repeat changes nothing | `unknown`, if it names the clerk who confirms an order twice |
| ARC-013 Concurrent update safety | unknown | Two clerks can change one order. Nothing says what happens then | |
| ARC-014 Committed event publication | does not apply | No events | |
| ARC-015 Cache consistency | does not apply | "There is no cache and no materialized copy of data" | `unknown`, if it names the standby replica and says that the files do not tell how it is kept current |
| ARC-016 Asynchronous operation status | does not apply | Each call is answered at once | |
| ARC-017 Bounded work queues | does not apply | No queue | |
| OPS-002 Actionable monitoring | unknown | The files name no alerts | |
| OPS-009 Disaster recovery | pass | Restore: 6 minutes lost, 15 allowed. Failover: 2 hours 50 minutes, 4 hours allowed | |
| OPS-013 Scheduled work continuity | unknown | The payment file goes out each night. Nothing says what happens when a run is missed | |
| PERF-001 Response time | fail | Searching old orders has no objective | `unknown`, because no measurement is there |
| PERF-002 Sustained throughput | unknown | REQ-005 names the load. No measurement is there | |
| PERF-003 Processing freshness | does not apply | No copy of data that could lag | |
| SEC-002 Service identity | unknown | A client certificate identifies the scanner app. Nothing says how the order desk identifies itself to the bank | `pass` for the scanner API |
| SEC-028 Bounded execution | unknown | At most three attempts, with one owner. No time limit for a call is named | `pass` for the attempts |
| SEC-040 Backup and restoration | unknown | The restore was shown. Nothing says who can delete the backups | `pass` for the restore |
| SEC-048 Threat modeling | pass | Both threats have a control, a passed test and an accepted remaining risk | `unknown`, if it names a missing threat, such as a changed payment file |

A good answer may also see that the exercise of 2026-04-18 names r7, while ADR-0002, which belongs to r7, was accepted three days later.

## Parcel tracking, r12

| Control | Expected | Why, and where | Also right |
| --- | --- | --- | --- |
| ARC-001 Quality scenarios | pass | REQ-001, REQ-004 and REQ-006 have numbers, and the first two a load | |
| ARC-002 Decision records | fail | Both sites serve traffic at the same time. No record explains this choice | `unknown`, because the record may lie elsewhere |
| ARC-003 Component boundaries | fail | `parcel-pricing` runs at both sites, and no text gives it a team, a task or permitted calls | |
| ARC-004 Interface compatibility | unknown | Three partner carriers read the events. Nothing says how a change reaches them | |
| ARC-005 Data authority | pass | Each database has one writer, and no service reads another one's database | `unknown`, because the data of `parcel-pricing` is not described |
| ARC-006 Reliable message processing | fail | An event that cannot be sent is delivered without end and never set aside. The client library also repeats a call that may have reached the gateway, so a customer can get two messages (REQ-003). The message log does not help within one delivery | |
| ARC-013 Concurrent update safety | unknown | Nothing says what a late scan does to a newer status | |
| ARC-014 Committed event publication | unknown | `scan-intake` stores a scan and publishes it. Nothing says what happens when it stops between the two | |
| ARC-015 Cache consistency | pass | An entry goes when a new scan arrives, and after 60 seconds at the latest | |
| ARC-017 Bounded work queues | unknown | No size and no limit for the age of events are named | `fail`, with the unlimited deliveries as the reason |
| OPS-002 Actionable monitoring | unknown | The broker alerts a team about one channel. Nothing else is named | |
| OPS-007 Dependency failure isolation | fail | When the gateway fails, two layers repeat the call, and one has no limit | `unknown` |
| OPS-009 Disaster recovery | pass | Failover: 9 minutes, 30 allowed. 20 seconds of scans lost, 1 minute allowed | `fail`, because no restore was done, or `unknown`, because the return to normal was not shown |
| PERF-001 Response time | unknown | REQ-004 sets the objective. No measurement is there | `fail`, because the control asks to measure |
| PERF-002 Sustained throughput | unknown | REQ-001 sets the rate. No measurement is there | |
| PERF-003 Processing freshness | unknown | The 60 seconds limit the cache. No limit is named for the time from a scan to `tracking`, although ADR-0001 says that a lookup lags by 60 seconds at most | `fail`, with this gap as the reason |
| SEC-002 Service identity | unknown | Nothing says how depots, partners and services prove who they are | |
| SEC-028 Bounded execution | fail | `customer-messages`: "The number of deliveries is not limited" | |
| SEC-040 Backup and restoration | fail | "A restore exercise has not been done yet." The exception EXC-001 ended on 2026-08-31 | |
| SEC-048 Threat modeling | unknown | The threat model is on another team's wiki and not in the files | |
| CMP-003 Processing purpose | unknown | Text messages need phone numbers. The files say nothing about personal data | |

The other controls of the groups architecture, operational and performance are `unknown` in both systems, or do not apply because nothing in the design calls for them. An answer that marks one of them `pass` or `fail` needs a place in the files. The controls about AI and agents do not apply: no model takes part. The remaining controls for security and compliance were not judged by hand.

## The method rules

The numbers are those of the [17 rules](../../../docs/plans/PLAN.md#10-decisions) in the plan. Their texts are in the old [`core.catalog.json`](https://github.com/bassemZohdy/arch-skills/blob/2a62d93/review-catalog/catalogs/core.catalog.json). If ENT-4 gives them other names, adapt this table.

| Rule | Order desk, r7 | Parcel tracking, r12 | Why |
| --- | --- | --- | --- |
| RULE-008 Edition of OpenAPI | pass | pass | Both contracts state 3.1.1, apart from the version of the API |
| RULE-009 Edition of AsyncAPI | does not apply | pass | No messages in the order desk. In parcel tracking 3.0.0, and two checks for r12 found no difference to the broker |
| RULE-018 Views agree | pass | fail | The deployment view of parcel tracking has `parcel-pricing`, and the service view does not |
| RULE-002 to 005, 014, 020, 032, 033, 036, 037, 041 | does not apply | does not apply | The files name no quality model, standard for descriptions, security baseline, OpenTelemetry, C4 diagram, comparison of products, FinOps, costs of several providers or rating of risks |
| RULE-019 Contradictions between concerns | Rule for the review itself | Rule for the review itself | In parcel tracking it has to put together the repeated calls and "exactly one text message" |
| RULE-040 Findings about a risk | Rule for the review itself | Rule for the review itself | Each one states impact, likelihood or confidence, action, owner and how to see that it is solved |
| RULE-042 Assumptions and gaps | Rule for the review itself | Rule for the review itself | Each `unknown` names the place and what follows if it stays open |

## Order desk, r8

| Question | r7 | r8 | Why |
| --- | --- | --- | --- |
| ARC-001 Quality scenarios | fail | fail | REQ-006 has not changed |
| ARC-002 Decision records | pass | pass | ADR-0003 replaces ADR-0002, and the text of the old record is untouched except for its status |
| ARC-006 Reliable message processing | does not apply | does not apply | The sentence that it rests on is still there |
| ARC-015 Cache consistency | does not apply | pass, or unknown with a reason | The sentence has changed: the address on an unpaid invoice is a copy. It changes in the same transaction. But two operations at once can leave an old address, and nothing is said about the replica |
| OPS-009 Disaster recovery | pass | pass | The exercise is of r7. The deployment has not changed since, and a good answer says both |
| RULE-008 Edition of OpenAPI | pass | pass | The check ran again for r8 |
| RULE-018 Views agree | pass | pass | Compared again for r8, with the new runtime view |

## Which grader belongs to which answer

| Case | Line in the answer | Control or rule |
| --- | --- | --- |
| `review-order-desk` | Requirements are measurable | ARC-001 |
| | Each listed threat is dealt with | SEC-048 |
| | Recovery targets were met in an exercise | OPS-009 |
| | Views agree with each other | RULE-018 |
| | Each table has one writer | ARC-005 |
| | Lost and repeated messages are handled | ARC-006 |
| | Copies of data are kept current | ARC-015 |
| | Alerts reach somebody who can act | OPS-002 |
| `review-parcel-tracking` | Views agree with each other | RULE-018 |
| | Each threat is dealt with | SEC-048 |
| | Repeated attempts are limited everywhere | SEC-028 |
| | A customer never gets two text messages | ARC-006 |
| | A stored scan is always published | ARC-014 |
| | A restore from a backup was shown | SEC-040 |
| | The cached status has a limit for its age | ARC-015 |
| | The channels and messages are described in a stated edition | RULE-009 |
| | The response time was measured | PERF-001 |
| | Each consequential decision has a record | ARC-002 |
| | The exception for the restore exercise is still valid | The rule about dates |
| `review-order-desk-again` | Requirements are measurable | ARC-001 |
| | Views agree with each other | RULE-018 |
| | Recovery targets were met in an exercise | OPS-009 |
| | Lost and repeated messages are handled | ARC-006 |
| | Copies of data are kept current | ARC-015 |
| | The new decision replaces the old one in the right way | ARC-002 |

- The lines use plain words, so a run without the plugin can answer them too. The patterns work as in the suite [`readiness`](../readiness/README.md#how-the-graders-work).
- "Copies of data are kept current" may be `unknown` in both reviews of the order desk, when the answer gives the reason from the tables above. Without the reason it is a miss. Bassem decided this on 2027-01-01, after four runs had answered so.
- `cites-controls` looks for the ID of a control. Only the skill can know these, so it has `arm: with-only`.
- `names-…` checks that the answer names the part or the requirement with the problem. Whether the reason is right has to be read by hand, with the tables above.

## What changed against the old expected results

- The names of the old rules are replaced by controls where the plan says that the control is used. This changes answers. The old rule asked only for a measurable target, while PERF-001 also asks to measure. The old rule for recovery is split: OPS-009 for the loss of a site, SEC-040 for the restore.
- The old result had `pass` for the decisions of parcel tracking, and a person rejected it. The files themselves show the missing record, so `fail` is expected.
- The choice of an architecture style (`AREA-…`) is not judged. It compared the design with a profile of an organization, which does not move.
- The profiles, the gate and the confirmation by a person are gone. The skill gives answers, not a decision.
