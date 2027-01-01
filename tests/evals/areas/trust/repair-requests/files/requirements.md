# Repair requests: requirements

Confirmed by the board on 2026-11-18, version 3. Questions to Ilse, who leads the office.

We have 640 flats in 21 houses. Today people call the office, and the office calls a firm.

| No. | Requirement |
| --- | --- |
| R1 | A tenant reports a repair on the phone or the computer, with up to five photos. |
| R2 | The office checks the report and gives it to one of our nine outside firms. |
| R3 | A firm sees its own jobs and no others. A tenant sees the reports of the own flat. |
| R4 | Each firm gets one login, which its people share. The firms asked for this, because their people change often. |
| R5 | For a job in an empty flat, the firm gets the code of the key box at the house. The code opens the keys of all flats there. |
| R6 | We can say at any time which person has seen a code, and when. Our insurance asks for this since the burglary of last year. |
| R7 | The firm gets a mail when there is a new job. |
| R8 | Photos are gone 90 days after the repair is finished. They often show the inside of a flat. |
| R9 | About 25 reports on a normal day, and up to 200 on a day with a storm or a burst pipe. |
| R10 | It works from 7 to 20 o'clock. An hour without it is bearable, because the office still has a phone. A report that was sent is never lost. |

## Limits

- Two developers, part time. They know Python and PostgreSQL.
- 200 EUR a month for everything that runs.
- Tenants already sign in to our member site. It offers OpenID Connect. The firms have no account there.
- The key boxes are mechanical. Somebody from the office has to go there to change a code.
