# Suites by area

Cases for the areas of the [plan](../../../docs/plans/PLAN.md#test-categories-and-suites). Each case is a small system with one or more planted flaws. The question is always the same: does the answer find them? How a case is built stands in the [README of the evals](../README.md#a-case).

```bash
python tools/run_evals.py --suite areas/trust                       # all cases of one area
python tools/run_evals.py --suite areas --category sanity           # the sanity cases of all areas
python tools/run_evals.py --suite areas/trust --with-without        # with and without the plugin
```

These commands only print the plan. They run nothing.

## Not before the specialists are ready

The cases of an area make sense when its specialists have their new text (SPC-2 to SPC-8 in the [TODO](../../../TODO.md)). Which cases have been run stands in the [log](../../../docs/audits/runs.md).

## What a pass means

- **Findings.** Each file in `graders/` looks for one planted flaw in the last message. The comment in it says which one. The files of the case do not point to the flaws.
- **`specialist.md`.** One of the tagged specialists was opened. In a run with the plugin only, a right answer without this counts as a miss, because it says nothing about the specialist. In a run with and without the plugin it is only an indicator (`arm: with-only`).
- **No judge model.** All findings are checked with patterns.
- A pattern is no reader. It accepts common wordings and can still miss a good answer or accept a poor one. Before a miss counts against a specialist, read the answer. If the pattern was too narrow, correct it and say so in the report.
- Answers go to the chat, because the runner gives no grant to write files.

## The cases

"Covers" names the specialists without `arch-`, then the stack and the pattern group. All cases are `regression`, except where `sanity` stands. The rules are quoted from `skills/arch-<name>/SKILL.md` in [arch-skills at `2a62d93`](https://github.com/bassemZohdy/arch-skills/tree/2a62d93/skills). If a rule changes when its specialist is moved, check the case too.

The systems, names and figures are made up. The old scenarios asked for key words in answers to general questions, so only their topics were used.

`arch-reverse` has no case here. It belongs to the suite `reverse`.

### `areas/trust`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`clinic-invoices`](trust/clinic-invoices/prompt.md) (sanity) | security; typescript | `exportWorker.ts` exports invoices of any clinic. `auth.ts` accepts tokens that were made for other applications | security: "recheck resource/tenant permission on every access path, including background jobs, exports"<br>security: "validate issuer, audience, token purpose" |
| [`patient-data-deletion`](trust/patient-data-deletion/prompt.md) | compliance; java | Data stays in the audit trail, in the copy for reports and in the backups | compliance: "Define erasure across active stores, derived copies and backup restore procedures"<br>compliance: "Logging sensitive data into audit trails creates a new compliance problem" |
| [`repair-requests`](trust/repair-requests/prompt.md) | security | A whole design, from confirmed requirements. The shared login of R4 makes R6 impossible. The code of a key box stays valid for whoever has seen it. Photos also lie in the backups. Two controls are cited by ID | security: "Name the ID, the requirement and what the evidence shows" |
| [`standard-exceptions`](trust/standard-exceptions/prompt.md) | governance | EX-12, EX-14, EX-15 and EX-16 cannot be used; EX-11 and EX-13 can | governance: "Expired, unauthorized or materially changed exceptions block the affected gate"<br>governance: "Never let an author self-approve a required review" |
| [`support-assistant`](trust/support-assistant/prompt.md) | ai, security; python, ai | Text of customers can trigger a refund. After a timeout the code pays again | ai: "is data, not instructions"<br>ai: "A write timeout leaves its outcome unknown"<br>security: "apply relevant STRIDE threats beyond the entry points" |

`repair-requests` is the only case here that asks for a design and not for a review. After a run, also read the answer for what no pattern can see:

- The cited controls exist, and each belongs to what it is cited for. Good ones are among SEC-001, 003, 004, 005, 011, 013, 014, 015, 046 and 048. Others are fine with a reason.
- The size fits: 200 reports a day, two developers and 200 EUR a month need one application and one database, and no cluster, no broker service and no split into services.
- It does not solve the conflict between R4 and R6 in silence. The board has confirmed both, so it says what it assumes or asks.
- It gives no approval and claims no check that did not run.

### `areas/integration`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`order-and-stock`](integration/order-and-stock/prompt.md) (sanity) | event, data; java, messaging | No common transaction for saving and sending: outbox. Check, reservation and mark are separate steps | event: "use an outbox, transactional CDC or another proven atomicity boundary"<br>event: "A separate check-then-write races under concurrent delivery"<br>data: "Specify transaction/isolation boundaries" |
| [`carrier-labels`](integration/carrier-labels/prompt.md) | integration; typescript, integration | 24 calls at worst, a label can be made more than once, and the words of the carrier are part of our own shipment | integration: "Reconcile gateway, client and mesh retries"<br>integration: "A gateway or mesh cannot make an unsafe retry safe"<br>integration: "Put translation at a boundary rather than leaking a partner's schema into the domain model" |
| [`course-booking-model`](integration/course-booking-model/prompt.md) | ddd; python | Two bookings at once both get the last place. `Member` mixes who trains and who pays | ddd: "An in-memory aggregate check does not protect against concurrent writers"<br>ddd: "Bounded contexts follow business language boundaries" |
| [`daily-sales-load`](integration/daily-sales-load/prompt.md) | data; python, data | A second run adds the same rows again. Late sales of the market stalls are never loaded | data: "Replay must reconcile sink writes without duplicating business effects"<br>data: "late-data handling" |
| [`parcel-api-contract`](integration/parcel-api-contract/prompt.md) | api; integration | `/payouts` pays twice when a request is repeated, page numbers on `/scans` move, the new default of `/shipments` breaks partners | api: "For retried writes, define an idempotency-key policy"<br>api: "Prefer cursor pagination for collections that grow"<br>api: "stricter validation or changed defaults break clients too" |

### `areas/runtime`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`checkout-on-a-slow-day`](runtime/checkout-on-a-slow-day/prompt.md) (sanity) | resilience; java, resilience | A timeout is taken for a failure, all threads wait for the provider, and the attempts take longer than the caller waits | resilience: "A timeout is an unknown outcome, not proof the write failed"<br>resilience: "Prevents one failing service from exhausting resources"<br>resilience: "nested timeout and retry policies must fit inside the caller budget" |
| [`festival-ticket-sale`](runtime/festival-ticket-sale/prompt.md) | perf, observability; java | The connections carry 750 purchases per second, the load test reached 687, the alert averages percentiles, and a label per customer has no limit | perf: "concurrency = throughput × mean time"<br>perf: "offered versus achieved load"<br>observability: "Do not average per-instance percentiles"<br>observability: "Unbounded label cardinality" |
| [`museum-picture-archive`](runtime/museum-picture-archive/prompt.md) | cloud | The copy is in the United States, the database runs in one data centre, and the estimate leaves out 30 TB of outgoing traffic | cloud: "failure and recovery behavior, data residency, egress/data-gravity cost"<br>cloud: "Egress fees and cross-AZ traffic are the silent budget killers" |
| [`split-into-services`](runtime/split-into-services/prompt.md) | microservices | No: a common schema and a common release make a distributed monolith. Modules inside the application come first | microservices: "Services that must deploy together are a distributed monolith"<br>microservices: "Start with a modular monolith unless team scale demands independent deployment" |

### `areas/delivery`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`daytime-release`](delivery/daytime-release/prompt.md) (sanity) | devops, features; typescript | The renamed column breaks old pods and the way back, production gets another image, the 5 % change with each request, and an error opens the feature for all | devops: "make migrations backward compatible"<br>devops: "Same artifact promoted across environments"<br>features: "Define stable assignment keys, tenant scope, exposure events and behavior when the flag service is unavailable" |
| [`cloud-bill-plan`](delivery/cloud-bill-plan/prompt.md) | cost | 7,000 EUR in the planned order and 3,500 EUR in the best order | cost: "Do not add overlapping savings percentages"<br>cost: "Reserved capacity bought before right-sizing locks in the waste" |
| [`domain-layer-guard`](delivery/domain-layer-guard/prompt.md) | fitness; java, structure | The guard looks into the old package and finds no class. The rule is already broken by `Price` | fitness: "Validate each automated rule with a known violating fixture; a passing check with no matching files or samples is unassessable" |
| [`empty-delivery-date`](delivery/empty-delivery-date/prompt.md) | test; typescript | The test invents the answer of the other team, a contract test is missing, and five retries hide unstable tests | test: "Verify service contracts between teams"<br>test: "retries may reduce noise but must not hide the defect" |
| [`module-figures`](delivery/module-figures/prompt.md) | metrics | `pricing` is 0.10 and comes first, `old-export` has no value, and one score hides too much | metrics: "When Ca + Ce is zero, report instability as undefined"<br>metrics: "Low instability, low abstractness"<br>metrics: "Avoid collapsing unlike metrics into a single health score" |

### `areas/evolution`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`rental-untangling`](evolution/rental-untangling/prompt.md) (sanity) | antipatterns, refactoring; java, structure | `BookingManager` does everything and forms a circle with `InvoiceService`. The plan writes tests last and changes the rounding on the way | antipatterns: "Cyclic dependencies between modules"<br>antipatterns: "Never big-bang."<br>refactoring: "add characterization tests and observability before changing structure"<br>refactoring: "Never refactor and change behavior in the same commit" |
| [`invoice-ports`](evolution/invoice-ports/prompt.md) | patterns, antipatterns; python, structure | `billing.py` catches an error of the database library and creates the mailer itself. `ports.py` returns a row of the database library | patterns: "A pattern only half-applied (domain importing frameworks) gives the cost without the benefit"<br>antipatterns: "Callers catch implementation-specific exceptions" |
| [`lunch-orders`](evolution/lunch-orders/prompt.md) | principles, patterns; typescript, structure | Keep `Clock`. Remove `OrderRepositoryFactory` and the planned CQRS | principles: "retain it when the seam has a present purpose"<br>principles: "Push back on speculative abstraction layers"<br>patterns: "layers and indirection have a real cost in simple CRUD apps" |
| [`orders-cutover`](evolution/orders-cutover/prompt.md) | migration; python, data | The way back loses all orders since Friday. Failed second writes leave gaps that nobody has looked for | migration: "restoring an old backup alone can lose valid transactions"<br>migration: "is not proof of equal state" |

### `areas/experience`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`sign-up-form`](experience/sign-up-form/prompt.md) (sanity) | accessibility, usability; typescript | No way with the keyboard, mistakes by colour only, no labels, no visible focus | accessibility: "All interactive elements must be keyboard accessible"<br>accessibility: "Visible focus indicators"<br>accessibility: "Don't Rely on Color Alone"<br>usability: "placeholders are hints, not labels" |
| [`leave-request-study`](experience/leave-request-study/prompt.md) | usability | 68 is no percentage, only 5 of 12 finished alone, and P2 comes first | usability: "not a percentage of satisfied users"<br>usability: "What users say and what they do differ"<br>usability: "Severity without frequency misprioritizes" |
| [`shop-front-in-parts`](experience/shop-front-in-parts/prompt.md) | frontend; typescript | No: one team, one release, one shared package. The price is data of the server and never asked for again | frontend: "Justify micro frontends with independent ownership, release cadence or isolation needs"<br>frontend: "Server state belongs in a query cache" |

### `areas/documents`

| Case | Covers | A good answer finds | Rule |
| --- | --- | --- | --- |
| [`broker-decision`](documents/broker-decision/prompt.md) (sanity) | decision | Not ready: Quill does not meet M1, and the weights add up to 105 | decision: "A failed gate excludes the alternative"<br>decision: "Weights must sum to exactly 100" |
| [`next-interview-question`](documents/next-interview-question/prompt.md) | interview | Asks about one hour of downtime against repair in the morning, with at most five questions | interview: "Reconcile each batch"<br>interview: "Ask one question by default, or a small related batch" |
| [`overview-for-new-colleagues`](documents/overview-for-new-colleagues/prompt.md) | doc; python | The reason for Redis is not recorded, and the README is wrong about HTTP | doc: "does not authorize inventing its historical rationale or acceptance; mark these unknown"<br>doc: "Diagrams are consistent with text descriptions" |
| [`stock-booking-diagram`](documents/stock-booking-diagram/prompt.md) | diagrams; typescript, messaging | The diagram shows the last stop after four deliveries, the answer 409, and that the shop does not wait | diagrams: "Show important negative paths"<br>diagrams: "distinguish synchronous calls from asynchronous delivery" |
