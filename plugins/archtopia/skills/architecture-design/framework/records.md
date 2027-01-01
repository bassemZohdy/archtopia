# Records of an architecture project

The format is called DAP: framework 1.0.0, records 2.0.0, criteria 1.0.0. Use it only when a project keeps formal records. A skill writes these files as text. Nothing in this folder computes or checks them.

`project-schema.json` names every field and every allowed value. When this page and the schema differ, the schema is right. `config.example.json` is an example of the settings, with empty places for the names that only people can fill in.

## The files

All paths start at one folder of the project, such as `docs/architecture/`.

| File | Holds |
| --- | --- |
| `architecture.md` | The architecture description: the twelve sections of arc42, as headings `## 1. …` to `## 12. …` |
| `sources.json` | SRC: talks, documents and code that statements come from |
| `requirements.json` | REQ |
| `constraints.json` | CON: limits that bind the design, and whether an exception is allowed |
| `design-elements.json` | DES: the parts and important statements of the design |
| `decisions.json` | ADR |
| `verification.json` | VER: how something will be checked, or was |
| `traceability.json` | The links between all of these |
| `process/config.json` | Scope, people with authority, limits, weights |
| `process/state.json` | Where the work stands |
| `process/questions.json`, `process/assumptions.json`, `process/exceptions.json` | Q, ASM, EXC |
| `process/reviews.json` | Who looked at what, for which revision, and the answer |
| `process/assessment.json` | The results of an evaluation, check by check |
| `process/history.jsonl` | One line of JSON for each round or change |
| `process/manifest.json` | `{"files": […]}`: every file that belongs to the baseline, with the evidence |

Each record file is a list. Evidence from outside is copied into the folder, with its address, version and date, because a web page can change. Never store passwords, keys or more personal data than needed.

## What every record has

`id`, `owner`, `source`, `source_revision`, `revision`, `baseline_revision` and `status`.

- **IDs** look like `REQ-001`, are unique in the whole project and are never used again.
- **`revision`** counts the changes of this record. **`baseline_revision`** says to which version of the whole it belongs.
- Replaced records stay, with the status `superseded`.
- Leave empty what is not known, and add a question. An invented owner or source is worse than an empty field.

## What the kinds add

| Kind | Status | What matters |
| --- | --- | --- |
| Source | `confirmed`, `unconfirmed`, `superseded` | Only a confirmed source with evidence carries a requirement |
| Requirement | `active`, `proposed`, `superseded`, `rejected` | Scope, priority (`must`, `should`, `could`, `wont`), acceptance criteria, verifications, dependencies. One about quality also names stimulus, environment, element, response and threshold |
| Constraint | `active`, `proposed`, `superseded`, `rejected` | Whether it binds, and whether it may be waived. A low priority is no permission to ignore a duty |
| Design element | `active`, `deprecated`, `superseded` | Significant or supporting, whether it needs a decision, which decisions, and the implications. An important element without its decision stays in the list, with the gap |
| Decision | `proposed`, `accepted`, `rejected`, `deprecated`, `superseded` | Context, alternatives, criteria, evidence, uncertainty, consequences, dependencies, what it replaces, and the implications |
| Verification | `planned`, `passed`, `failed`, `superseded` | Method, limit for passing, environment, targets. `passed` and `failed` need evidence |
| Question | `open`, `answered`, `superseded` | Effect, and whether it blocks |
| Assumption | `open`, `validated`, `rejected`, `superseded` | Effect, when it has to be checked, and whether it blocks |
| Exception | `pending`, `approved`, `rejected`, `expired` | The duty, the reason, the remaining risk, what is done against it, until when, and who approved it with which evidence |

**Implications** of a design element or a decision say, one by one, whether it touches security, privacy or compliance, cannot be undone, has a high risk or touches several teams, and what it costs with currency and period. They decide which people have to look at it. When in doubt, set them.

## Evidence

A place names a file from the manifest and the spot in it:

- a pointer in a JSON file: `requirements.json#/0/id`
- the exact heading in a Markdown file: `architecture.md#3. Context and Scope`
- an exact quote of twelve characters or more in another text file

A word that happens to stand somewhere in a file is no evidence. Neither is a file name for a JSON file without a pointer.

## Links

Each link has `from`, `to`, `type`, `rationale` and `evidence`. The types are in the schema, such as `requirement_to_design` or `design_to_verification`.

- A requirement leads from its source to a design element and on to a verification.
- If the design element needs a decision, the way goes over an accepted one that is linked to the requirement as well.
- A verification names its targets, and the links say the same.
- A replaced decision, a circle or a link to something that is not there justifies nothing.

A table of requirements and their design is a view made from these links. Do not maintain it as a second truth.

## State

`process/state.json` has a `revision` that goes up by one with each save, and `state` with:

- the run, the stage and the mode, the versions of the format, and the baseline revision
- the round, the minutes used, and the questions that are answered or pending
- the results of the gates so far, the pending reviews and the next action
- `stability`: whether the owners of the requirements confirmed them, who took part, in which round, and the evidence
- findings that block, conflicts with fixed limits, and work that was begun and not finished

Before you save, read the file again. If its revision is not the one that you started from, somebody else has worked on it: merge first, and do not overwrite.

## How the work moves

- An interview ends with the confirmed requirements. It does not turn into a design by itself.
- A changed requirement leads back to the interview, a changed design to the design, a changed authority to the reviews. Follow the links to see what else is touched.
- After a change, give the baseline a new revision. An approval or an assessment that names an older revision is stale. Record a new one. Never move the old one over.

## Reviews and authority

- A review in `process/reviews.json` has `id`, `kind`, `targets`, `status`, `reviewer`, `baseline_revision`, `reviewed_at`, `expires_at` and `evidence`.
- The kinds are `architecture`, `security`, `privacy`, `compliance`, `irreversible`, `high_risk`, `cross_team` and `cost`.
- Each accepted decision of importance needs an architecture review. The implications add the others.
- Only a person whom `process/config.json` names for that kind can approve. If nobody is named, the question goes to the user. An agent approves nothing, and what it writes down about a person is a statement, not a signature.
- A duty that allows no exception cannot have one.

## Settings

Copy `config.example.json` and have people fill in and approve it: who decides, who reviews, what counts as a high risk, from which cost on, how long an interview may take, and the four weights. The numbers in the example are examples. Without approved weights there is no overall score, and all other findings still count.

## Fields for checksums

The optional tool of this repository compares files by checksum. Its guide says which fields it needs and prints the values. Skills never write such a value and leave the field out or empty: a made-up one looks like proof. Without them, the tool counts the assessments as unknown and says so.

## Evaluation

The skill `architecture-readiness` holds the criteria, the counting rules and the gates. Its results go to `process/assessment.json`, one entry for each check: `id`, `dimension`, `target_id`, `criterion`, `result`, `baseline_revision`, `assessor`, `evidence` and `rationale`. The file groups them by dimension.

Reports go to a new file in `evaluations/`, only when the user asks for it, and never over an older one. That folder does not belong to the baseline. A report may be published while gates are still open, and publication is not architecture approval.
