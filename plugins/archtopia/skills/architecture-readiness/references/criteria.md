# Criteria

Every check has an ID of three parts: `dimension:target:criterion`. The names in code style are the ones that the optional tool uses, so the results can be compared.

## Requirements quality

`requirements_quality`: eleven checks for each requirement that is active and in scope, and six for the whole set. None of them can be left out.

A requirement that the scope lists as "won't have this time" is not active. Replaced ones do not count either.

| Criterion, for each requirement | Passes when |
| --- | --- |
| `necessary` | A need of a stakeholder, a quality goal or a binding constraint stands behind it |
| `outcome_or_constraint` | It states what is needed, not how to build it. A prescribed solution is recorded as a constraint with its source |
| `unambiguous` | It can be read in only one way |
| `complete` | It has the conditions and the behavior that somebody needs to build and check it |
| `singular` | It states one thing |
| `correct` | It says what the stakeholder confirmed |
| `conformant` | It has the agreed form, with source, owner, priority, scope and status. A quality requirement names the situation, the part, the response and a threshold |
| `feasible` | Evidence shows that it can be done, or there is a planned step to find out |
| `traceable` | It has a stable ID, a source, and links to the design and to a verification |
| `verifiable` | It has a measurable acceptance criterion, a method and an owner of the verification |
| `bounded` | Its scope and its release are named, with what it depends on and what it leaves out |

| Criterion, for the target `baseline` | Passes when |
| --- | --- |
| `consistent` | No requirement contradicts another one or a constraint |
| `coverage` | The stakeholders and the important scenarios are covered, and what is left out has a reason |
| `dependency_closure` | Everything that a requirement depends on is in the set or named as outside |
| `collectively_feasible` | The requirements can be met together |
| `affordable` | Together they fit the budget and the effort, and the uncertainty is written down |
| `confirmed_stable_baseline` | In a last round, the owners of the requirements confirmed the set, nothing was added, removed or changed, and no blocking question was open. Silence is not a confirmation |

## Decision coverage

`decision_coverage`: ten checks for each significant decision in scope that is proposed, accepted or rejected. Superseded ones do not count.

Start from the list of design elements, not from the list of records. A design element that needs a decision and has none is the target `missing:DES-…`, and its ten checks fail.

| Criterion | Passes when |
| --- | --- |
| `id_owner` | It has a stable ID and an owner |
| `decision_statement` | One sentence says what was decided |
| `context` | The problem and the situation are described |
| `alternatives` | Real alternatives were compared, the simpler one or "leave it as it is" included |
| `criteria_evidence` | The criteria, the requirements behind them, the evidence and what is uncertain are named |
| `consequences` | It says what follows, also the bad side |
| `dependencies` | Related decisions and design elements are linked |
| `status` | The status is named, and links to what it replaces or what replaced it |
| `authority` | The person who accepted it is named and may do that |
| `review_disposition` | The required reviews are there, for this revision |

## Traceability

`traceability` has no checks of this kind. It is counted from the links, as `SKILL.md` says: the lower one of the forward and the backward share.

## Documents

`artifact_completeness`: three checks for each of the twelve sections of the architecture description, and three for each of the eight groups of records. That is 60 when nothing is left out.

**Sections,** as targets `arc42:<name>`, in the order of arc42: `introduction_goals`, `constraints`, `context_scope`, `solution_strategy`, `building_blocks`, `runtime`, `deployment`, `crosscutting`, `decisions`, `quality_requirements`, `risks_debt`, `glossary`.

| Criterion | Passes when |
| --- | --- |
| `content` | The section says something about this system. An empty one, "TBD" or a template text does not |
| `evidence` | Its statements point to requirements, decisions or other evidence |
| `consistency` | It agrees with the other sections and with the records |

**Groups of records,** as targets `records:<name>`: `requirements`, `decisions`, `traceability`, `verification`, `questions_assumptions`, `checkpoint_history`, `configuration`, `reviews_exceptions`.

| Criterion | Passes when |
| --- | --- |
| `presence` | The records are there |
| `schema` | They have the agreed fields. For projects in the record format, `project-schema.json` in `../architecture-design/framework/` names them |
| `baseline` | They belong to the evaluated revision |

A project that keeps these things in another form, such as tables in one document, can pass. What counts is that the content is there and can be found.
