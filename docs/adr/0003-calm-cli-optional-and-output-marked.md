# ADR-0003: The CALM CLI is optional, and output says whether it was validated

- **Status:** Accepted (agreed with Bassem, 2026-12-30). The parts marked *Proposed* became final with the plan, the same day.
- **Date:** 2026-12-30

## Context

`calm validate` needs Node. Many users will not have it. A model can write CALM JSON that looks right and is not, and a reader cannot see the difference.

## Decision

- Use `calm validate` when it is already installed. Never install or download it.
- Without it, use the catalog as reference text.
- *Proposed:* every CALM architecture that a skill writes has `metadata.archtopia.validation.status`: `unvalidated`, `failed` or `validated`. It starts as `unvalidated`, and each edit sets it back.
- *Proposed:* the answer to the user states the same status.
- `validated` covers structure only. It is never evidence that a control is met.

## Alternatives

- **Status only in the answer:** lost as soon as the file is shared.
- **Status in the file name:** links break when it changes.
- **A CALM decorator in a second file:** proper CALM, but easily separated from the architecture.

## Consequences

- CALM CLI 1.78.0 accepts the mark in strict mode (checked 2026-12-30).
- The mark is written by the model, not signed. A project that needs proof runs `calm validate` in its own CI.
