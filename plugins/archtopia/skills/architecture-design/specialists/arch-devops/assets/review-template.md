# DevOps Review Template

## DevOps Review: [System]

### Infrastructure
| Component | Tool | Status |
|-----------|------|--------|

### CI/CD Pipeline
| Stage | Tool | Duration | Success Rate |
|-------|------|----------|--------------|

### Kubernetes
| Aspect | Configuration | Status |
|--------|--------------|--------|

### Security
| Concern | Implementation | Verified |
|---------|---------------|----------|

### Controls checked

One row for each control that was looked up in the catalog. Without evidence the answer is `unknown`.

| Control ID | Requirement in short | Risk or stage | Answer: pass / fail / unknown / does not apply | Evidence or what is missing |
| --- | --- | --- | --- | --- |

Groups that would fit but were not opened:
Patterns considered, by ID, and why each was taken or left:

### Recommendations
1. [Improvement]

## Scope, evidence and DAP handoff

For standalone use, omit inapplicable process fields; do not invent a DAP run.

| Field | Recorded value |
| --- | --- |
| Scope, run, stage and baseline revision | |
| REQ / CON / DES / ADR IDs and source revisions | |
| Findings: ID, target, observed/proposed/unknown, evidence locator, rationale, uncertainty | |
| Alternatives and consequences | |
| Required human review, authority and disposition evidence | |
| Affected dependencies, supersessions and stale approvals | |
| Open Q / ASM / EXC IDs, owner and next action | |
| Contribution status: complete for scope / provisional / blocked | |

### Domain evidence

Record artifact identity and provenance, environment ownership, promotion approvals, rollout/rollback thresholds and verification evidence.

### Verification plans and results

| VER ID | Protected IDs | Method and environment | Acceptance threshold | Owner | Planned/executed status | Actual evidence locator |
| --- | --- | --- | --- | --- | --- | --- |

Leave execution evidence empty for planned verification. A recommendation,
checkbox or generated test is not proof of implementation or human approval.
