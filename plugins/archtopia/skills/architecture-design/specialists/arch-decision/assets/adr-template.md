# Architecture Decision Record (ADR) — MADR format

Based on the [MADR](https://adr.github.io/madr/) (Markdown Any Decision Records) format. Use for recording any significant architectural decision and its context.

The consequences, the pros and cons, the controls, the validation and the links are optional.
Leave out a part that has no content, and leave out this introduction.

---

# [short title of solved problem and solution]

- **Status:** [Proposed | Accepted | Deprecated | Superseded by [ADR-xxx]]
- **Date:** [YYYY-MM-DD]
- **Deciders:** [Names/Roles]
- **Tags:** [topic1, topic2]

## Context and Problem Statement

[Describe the context and problem statement, e.g., in free form using two to three sentences. You may want to articulate the problem in form of a question.]

## Decision Drivers

- [driver 1, e.g., a force, facing concern, …]
- [driver 2, e.g., a force, facing concern, …]

## Considered Options

- [option 1]
- [option 2]
- [option 3]
- [option N]
- Do Nothing

## Decision Outcome

**Chosen option:** "[option 1]", because [justification. e.g., only option which meets strong decision driver | which resolves force | …].

**Positive Consequences:**

- [e.g., improvement of quality attribute satisfaction, follow-up decisions required, …]

**Negative Consequences:**

- [e.g., compromising quality attribute, follow-up decisions required, …]

## Pros and Cons of the Options

### [option 1]

- Good, because [argument a]
- Good, because [argument b]
- Bad, because [argument c]
- …

### [option 2]

- Good, because [argument a]
- Good, because [argument b]
- Bad, because [argument c]
- …

## Controls checked

One row for each control that was looked up in the catalog. Without evidence the answer is `unknown`.

| Control ID | Requirement in short | Alternative | Answer: pass / fail / unknown / does not apply | Evidence or what is missing |
| --- | --- | --- | --- | --- |

Groups that would fit but were not opened:
Patterns considered, by ID, and why each was taken or left:

## Validation

[Describe how the decision is validated, e.g., a fitness function, CI check, or review cadence.]

## Links

- [Link type] [Link to ADR], for example: Refined by [ADR-0005]
- [Related issue or PR]
