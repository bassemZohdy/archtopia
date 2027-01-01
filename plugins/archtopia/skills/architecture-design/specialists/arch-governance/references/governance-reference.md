# Architecture Governance Reference

This file adds to `../instructions.md`. The principles, the board, the review types, the
exception process, the debt process and the metrics stand there and are not repeated here.

Roles, approval assignments, cadences and numeric targets are examples. Use the organization's adopted authority matrix and policy; these lists do not grant an agent approval authority.

**Source:** TOGAF, ISO/IEC/IEEE 42010, The Open Group, industry practice

## Governance Components

| Component | Description |
|-----------|-------------|
| **Principles** | Guiding rules for architecture |
| **Standards** | Mandatory requirements |
| **Policies** | Rules for compliance |
| **Guidelines** | Recommended practices |
| **Processes** | How to comply |
| **Metrics** | How to measure compliance |

## What larger organizations add

| Area | Addition |
|------|----------|
| **Principles** | Accountability: clear ownership and responsibility |
| **Board activities** | Ongoing training and education |
| **Review types** | Emergency review after an incident |
| **Review checklist** | Completeness of the documentation |
| **Exceptions** | Periodic review of all open exceptions; a category for schedule exceptions, approved by project management |
| **Debt** | A category for missing or outdated documentation; tracking of the trend |
| **Metrics** | Share of significant decisions that are documented |
| **Tools** | A decision log that tracks the ADRs |

## Architecture Decision Records (ADRs)

For a short form use `../../arch-doc/references/adr-template.md`. For a decision with
criteria and weights use `arch-decision`.

- Store in version control
- Use present tense imperative verbs
- One decision per ADR
- Include rationale and consequences
- Never delete, only amend or supersede
