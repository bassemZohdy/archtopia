# API Design Template

## API Design: [API Name]

### Style
- Type: [REST/GraphQL/gRPC]
- Base URL: [URL]

### Endpoints
| Method | Path | Description | Auth |
|--------|------|-------------|------|

### Data Models
```json
{
  "ModelName": {
    "field": "type"
  }
}
```

### Error Format
Media type: `application/problem+json` ([RFC 9457](https://www.rfc-editor.org/rfc/rfc9457)) or the existing published format: [Format]
```json
{
  "type": "[Problem type URI]",
  "title": "[Short summary]",
  "status": 400,
  "detail": "[Occurrence-specific explanation]"
}
```

### Controls checked

One row for each control that was looked up in the catalog. Without evidence the answer is `unknown`.

| Control ID | Requirement in short | Operation or target ID | Answer: pass / fail / unknown / does not apply | Evidence or what is missing |
| --- | --- | --- | --- | --- |

Groups that would fit but were not opened:
Patterns considered, by ID, and why each was taken or left:

### Versioning
- Strategy: [URI/Header]
- Current version: [Version]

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

Record contract version, producer/consumer owners, auth boundaries, compatibility policy, idempotency and negative/contract verification.

### Verification plans and results

| VER ID | Protected IDs | Method and environment | Acceptance threshold | Owner | Planned/executed status | Actual evidence locator |
| --- | --- | --- | --- | --- | --- | --- |

Leave execution evidence empty for planned verification. A recommendation,
checkbox or generated test is not proof of implementation or human approval.
