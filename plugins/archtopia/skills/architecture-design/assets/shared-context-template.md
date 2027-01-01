# Shared Architecture Context

Give each specialist the part that concerns it, and update this after each answer. Delete rows that are genuinely
not applicable; never delete open questions.

## Problem & Business

| Field | Value |
|-------|-------|
| Problem statement | |
| Business goals | |
| Stakeholders | |
| Expected deliverables | |

## Requirements

| Field | Value |
|-------|-------|
| Functional requirements | |
| Quality attributes (prioritized) | |
| Integration requirements | |
| Expected scale | |
| Availability / recovery (RTO/RPO) | |

## Constraints & Environment

| Field | Value |
|-------|-------|
| Constraints | |
| Assumptions | |
| Existing systems | |
| Preferred technologies (preferences, not mandates) | |
| Prohibited technologies | |
| Deployment environment | |
| Security & compliance requirements | |
| Data residency requirements | |
| Budget / delivery constraints | |

## Classification

| Dimension | Value |
|-----------|-------|
| Initiative | greenfield / modernization / migration / integration / review |
| Style tendency | |
| System type | |
| Environment | |
| Criticality | |
| Processing modes | |

## Working State

| Field | Value |
|-------|-------|
| Selected architectural style | |
| Decisions already made (ID, decision, where it comes from) | |
| Open questions | |
| Identified risks | |
| Selected controls and patterns (ID, why, open or met) | |
| Selected specialists | |
| Status of each specialist (not read / read / answer used) | |

## State of the records

Only for projects that keep formal records, see `framework/records.md`.

| Field | Value |
|-------|-------|
| Versions of the record format | |
| Artifact root and baseline revision | |
| Stable record IDs (SRC, REQ, CON, DES, ADR, VER, Q, ASM, EXC) | |
| Interview round and elapsed budget | |
| Convergence gate results and evidence | |
| Review authority and pending dispositions | |
| Revision of the candidate | |
| Evaluation report and stale status | |
| Next action and blocking owner | |

## Update Rules

- Merge only confirmed findings and ratified decisions after each specialist's answer.
- A specialist may propose a change to an approved decision; `architecture-design`
  records it and obtains the configured human authority's disposition. Agent
  synthesis is not approval. Supersede substantive accepted/rejected reasoning.
- Every decision entry links back to the requirement(s) or quality attribute(s)
  that motivated it.
- Never store credentials or unnecessary sensitive interview content in process
  state. Save a checkpoint after each round and substantive change, and reject a
  concurrent revision instead of overwriting it.
