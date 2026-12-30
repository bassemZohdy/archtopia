# Decision checks, baseline revision 2.0

Significant design elements that need a decision:

| Design element | Decision record |
| --- | --- |
| DES-1 Order service | ADR-1, accepted |
| DES-2 Search index | ADR-2, accepted |
| DES-3 Archive | ADR-3, accepted |
| DES-4 Payment provider | None |

Assessed on revision 2.0. The evidence for each result is the decision record itself. An empty cell means that nobody has assessed this check.

| Check | ADR-1 | ADR-2 | ADR-3 |
| --- | --- | --- | --- |
| ID and owner | pass | pass | pass |
| Decision statement | pass | pass | pass |
| Context | pass | pass | pass |
| Alternatives | pass | fail | pass |
| Criteria and evidence | pass | | pass |
| Consequences | pass | pass | pass |
| Dependencies | pass | pass | not applicable (1) |
| Status | pass | pass | pass |
| Authority | pass | pass | pass |
| Review | pass | | not applicable (2) |

Both exclusions were decided by the head of architecture, who has the authority for decisions here. Evidence: minutes of 2026-11-18, item 4.

1. Reason: the archive depends on no other decision.
2. Reason: the archive falls under the group-wide review of the storage platform.
