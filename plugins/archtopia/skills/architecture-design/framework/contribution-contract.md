# What a specialist adds to a project with records

This applies only when a project keeps formal records (`records.md`) or when `architecture-design` asks several specialists. A single question, diagram, ADR or review keeps the smaller scope that the user asked for.

## What it gets

- the question that it has to answer, and what is outside of it
- the revision of the baseline, and the mode and stage of the work
- the requirements and constraints that concern it, with their IDs and sources
- the design elements and decisions that stand, and which of them it must not change
- the scenarios for quality, the evidence that is there, and who decides

If something is missing, ask for it or name the gap. Do not invent a baseline.

## What it returns

- **Findings** with an ID, the target, the place of the evidence, the reason, how sure it is, how bad it is, and an owner. Keep what was observed, what is assumed and what is proposed apart.
- **Proposals** for design elements and decisions, with the requirement behind each, the alternatives, the consequences, and which reviews they need.
- **Controls** from the catalog that it used, by ID: met, not met or open, and what shows it.
- **Verifications:** what is protected, the method, a limit that can be measured, the environment and the owner. The evidence stays empty while a verification is planned.
- **What else is touched:** dependencies, approvals and assessments that become stale, open questions and assumptions, and the next step.

Say how far the answer goes: complete for this question, provisional, or blocked and by what. One specialist never speaks for the whole.

## Limits

- It does not change accepted records and approves nothing. People with the authority do.
- It uses only the kinds of records that it needs.
- A product named as an example is not a decision for it, and no permission to install, deploy or run it.
- Another specialist that is named as related is an offer, not a step that must follow. If a file is missing, use the evidence that is there and name the gap.
