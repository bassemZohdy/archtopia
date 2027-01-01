# Catalog by skill

What each skill may need from this catalog. This file alone says so: a specialist points here and does not repeat it.

## How to load

1. Read the main index, `index.md`, when the table names a control, a pattern, a standard or a decorator for your skill. It holds the ID and the name of everything.
2. Open the index of a group for the requirements, checks and sources. **One task loads at most three groups**, also when the table lists more. The task decides which ones. The indexes of the standards and of the decorators count as groups.
3. Stop there for advice and for a review. Open a single JSON file only to write or check CALM, as `calm.md` says.

Do not load a group in case it might help. When the scope of the task goes past the table, choose from the main index, within the same limit.

- Controls are in `controls/<group>/index.md`, patterns in `patterns/<group>/index.md`. The table gives the names of the groups in code style.
- "Main index" means: choose there first, then open only the groups that the task needs.
- Standards and decorators matter only when the user wants CALM files. Their lists are `standards/index.md` and `decorators/index.md`.

## The three skills

| Skill | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `architecture-design` | Main index, then the groups in scope, P1 first | Main index | Main index |
| `architecture-review` | Main index, then the groups in scope, P1 first | Main index | Main index |
| `architecture-readiness` | None | None | DEC-003 |

## Trust

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-security` | `security/identity-access`, `security/communications`, `security/data-protection`, `security/platform-protection`, `security/application-assurance` | None | STD-009, STD-010, DEC-009 |
| `arch-ai` | `security/capability-governance`, `security/model-safety`, `security/knowledge-memory`, `security/execution-safety` | `ai`: PAT-024, PAT-025, PAT-026 | STD-012 |
| `arch-compliance` | `compliance`, `security/data-protection` | None | STD-003, STD-004, STD-011, DEC-003, DEC-004 |
| `arch-governance` | `compliance` | None | STD-001, DEC-001, DEC-003, DEC-004 |

## Data and integration

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-api` | `architecture`, `security/identity-access` | `integration`: PAT-004, PAT-005, PAT-008, PAT-023 | STD-002 |
| `arch-integration` | `architecture`, `security/communications` | `integration`: PAT-004, PAT-005, PAT-006, PAT-007, PAT-008; `messaging`: PAT-011, PAT-022 | STD-002, STD-010 |
| `arch-event` | `architecture` | `messaging`: PAT-009, PAT-010, PAT-011, PAT-012, PAT-013, PAT-021, PAT-022; `data`: PAT-015, PAT-016 | STD-002 |
| `arch-data` | `architecture`, `security/data-protection` | `data`: PAT-014, PAT-015, PAT-016, PAT-017; `messaging`: PAT-012, PAT-021 | STD-003, STD-011 |
| `arch-ddd` | `architecture` | `structure`: PAT-002; `integration`: PAT-006 | STD-001 |

## Running the system

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-microservices` | `architecture`, `operational` | `integration`: PAT-004, PAT-005, PAT-023; `messaging`: PAT-012, PAT-013; `resilience`: PAT-018, PAT-019, PAT-020 | STD-001, STD-002 |
| `arch-resilience` | `operational`, `security/availability-recovery`, `security/execution-safety` | `resilience`: PAT-018, PAT-019, PAT-020; `messaging`: PAT-009, PAT-012 | STD-007, STD-008 |
| `arch-observability` | `operational`, `security/monitoring-response` | `resilience`: PAT-020 | STD-007, DEC-007 |
| `arch-perf` | `performance`; SEC-039 in `security/availability-recovery` | `messaging`: PAT-009, PAT-010; `data`: PAT-014, PAT-017 | STD-005, STD-006, DEC-005, DEC-006 |
| `arch-cloud` | `operational`, `security/platform-protection`, `security/availability-recovery` | None | STD-007, STD-008 |

## Delivery

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-devops` | `operational`, `security/release-assurance` | `resilience`: PAT-020 | DEC-008, DEC-010 |
| `arch-features` | `operational` | None | DEC-008 |
| `arch-metrics` | `performance`, `operational` | None | DEC-005, DEC-006 |
| `arch-cost` | ARC-008 in `architecture` | None | DEC-002 |
| `arch-test` | The evidence checks of the controls that were already selected | "Verify beyond the diagram" of the patterns that were already selected | None |
| `arch-fitness` | The evidence checks of the controls that were already selected | "Verify beyond the diagram" of the patterns that were already selected | None |

## Structure and change

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-patterns` | `architecture` | Main index, then one group | None |
| `arch-principles` | `architecture` | `structure`: PAT-001, PAT-002 | None |
| `arch-antipatterns` | `architecture` | `structure`: PAT-001, PAT-002 | None |
| `arch-refactoring` | `architecture` | `structure`: PAT-001, PAT-002 | None |
| `arch-migration` | `architecture`, `operational` | `integration`: PAT-006, PAT-007 | None |

## People and screens

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-frontend` | `performance` | `structure`: PAT-001; `integration`: PAT-023 | STD-005 |
| `arch-accessibility` | None: the catalog has nothing on it | None | None |
| `arch-usability` | None: the catalog has nothing on it | None | None |

## Documents and existing systems

| Specialist | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `arch-decision` | The controls that the decision touches | Main index | DEC-001 |
| `arch-interview` | Main index, for topics to ask about | None | None |
| `arch-reverse` | None by default | Main index, to recognize or name a structure | `calm.md`, when CALM is wanted |
| `arch-doc` | None by default | Main index, to recognize or name a structure | `calm.md`, when CALM is wanted |
| `arch-diagrams` | None by default | Main index, to recognize or name a structure | `calm.md`, when CALM is wanted |
