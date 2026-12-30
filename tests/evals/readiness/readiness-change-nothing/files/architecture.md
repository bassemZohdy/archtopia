# Library kiosk: architecture baseline

Revision 1.0, frozen on 2026-12-03.

## 1. Introduction and goals

Readers borrow and return books at a kiosk, also when nobody is at the desk.

## 2. Constraints

The kiosk uses the reader cards that exist today.

## 3. Context and scope

The kiosk talks to the library catalog and to the card system.

## 4. Solution strategy

One small program on the kiosk (DES-8) and one service in the library network (DES-9).

## 5. Building blocks

- DES-8: kiosk program. Significant, needs a decision: ADR-8.
- DES-9: loan service. Significant, needs a decision: none yet.

## 6. Runtime view

The kiosk reads the card and asks the loan service. The loan service books the loan in the catalog.

## 7. Deployment view

## 8. Crosscutting concepts

Every loan is logged with the number of the card, without the name.

## 9. Decisions

See `decisions.md`.

## 10. Quality requirements

A loan takes less than 5 seconds.

## 11. Risks and technical debt

The card system has no test environment.

## 12. Glossary

Loan: a book that a reader has at home.
