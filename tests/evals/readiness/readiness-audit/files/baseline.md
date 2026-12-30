# Parcel lockers: architecture baseline

Revision 1.2, frozen on 2026-11-20. Scope: release 1.

## Requirements

| ID | Requirement | Owner |
| --- | --- | --- |
| REQ-1 | A courier books a locker in less than 2 seconds | Head of delivery |
| REQ-2 | A customer opens the locker with a code | Head of customer service |
| REQ-3 | The customer gets the code within one minute | Head of customer service |

The notes of the talks with the owners are kept somewhere else. They are not in this folder.

## Design elements

All three are significant, and each needs an accepted decision.

| ID | Name | Serves | Decision |
| --- | --- | --- | --- |
| DES-1 | Booking service | REQ-1 | ADR-1 |
| DES-2 | Customer register, holds names and phone numbers | REQ-2 | ADR-2 |
| DES-3 | Message service, sends the codes | REQ-3 | None yet |
