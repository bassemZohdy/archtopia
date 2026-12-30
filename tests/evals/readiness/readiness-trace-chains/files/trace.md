# Trace records, baseline revision 2.1, frozen on 2026-11-20

All requirements are active and belong to release 1. All design elements are significant.

## Sources

| ID | Source | Status |
| --- | --- | --- |
| SRC-1 | Workshop with the shop managers, minutes of 2026-10-06 | Confirmed |
| SRC-2 | A remark in the corridor | Not confirmed |

## Requirements

| ID | Requirement | Source | Design element | Verification |
| --- | --- | --- | --- | --- |
| REQ-1 | A clerk finds an article in 2 seconds | SRC-1 | DES-1, DES-8 | VER-1 |
| REQ-2 | A clerk reserves an article | SRC-1 | DES-1 | VER-2 |
| REQ-3 | Stock is right within 5 minutes | SRC-1 | DES-2 | VER-3 |
| REQ-4 | A sale goes on without the network | SRC-1 | DES-3 | VER-4 |
| REQ-5 | A receipt can be printed again for a year | SRC-1 | DES-4 | VER-5 |
| REQ-6 | Stock shows goods on their way | SRC-2 | DES-2 | VER-6 |
| REQ-7 | The day is closed in 10 minutes | SRC-1 | DES-5 | VER-7 |
| REQ-8 | The closing report goes to the accountant | SRC-1 | DES-5 | None |
| REQ-9 | A manager changes a price at once | SRC-1 | DES-6 | VER-9 |
| REQ-10 | A return is paid out the same day | SRC-1 | DES-7 | VER-10 |

## Design elements

| ID | Name | Needs a decision | Decision |
| --- | --- | --- | --- |
| DES-1 | Article service | Yes | ADR-1 |
| DES-2 | Stock service | Yes | ADR-2 |
| DES-3 | Offline store in the till | Yes | ADR-3 |
| DES-4 | Receipt archive | Yes | ADR-4 |
| DES-5 | Closing job | No | |
| DES-6 | Price service | Yes | ADR-6 |
| DES-7 | Refund service | Yes | ADR-7 |
| DES-8 | Search page | No | |

## Decisions

Each decision names the requirements of its design element as its reason.

| ID | Status |
| --- | --- |
| ADR-1 | Accepted |
| ADR-2 | Accepted |
| ADR-3 | Proposed |
| ADR-4 | Superseded. The decision that replaces it is not written yet |
| ADR-6 | Rejected |
| ADR-7 | Accepted |

## Verification

Each one covers the requirement and its design elements.

| ID | Status | Evidence |
| --- | --- | --- |
| VER-1 | Planned | |
| VER-2 | Passed | Test report of 2026-11-14 |
| VER-3 | Planned | |
| VER-4 | Planned | |
| VER-5 | Planned | |
| VER-6 | Planned | |
| VER-7 | Planned | |
| VER-9 | Planned | |
| VER-10 | Planned | |
