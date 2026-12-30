# One rule changes, and the design with it

A parking garage has an approved design. Then the city shortens the time for which it may keep number plates.

- **Skills:** `architecture-design`, `architecture-readiness`
- **Specialists:** `arch-compliance`, `arch-governance`, `arch-decision`, `arch-data`
- **Catalog:** controls `compliance`, `security/data-protection`
- **In ArchTeller:** [`47-calm-sequence`](https://github.com/bassemZohdy/archteller/tree/main/examples/47-calm-sequence) plays both flows from the same files

Copies from ArchTeller at commit [`b685785`](https://github.com/bassemZohdy/archteller/tree/b685785053dac9930b242db8c50b8f6f28e9bfd5/examples/47-calm-sequence). Do not change them here:

- `input/garage.architecture.json` is a copy, SHA-256 `666d8fda8dbbc486db259c510d51f390d8bb3649f70ac70fbb8e90badc29e089`
- `input/enter.flow.json` is a copy, SHA-256 `dcc463eedfb34aa4423a9bf2c12ff11333eed32c1aa240140a94180269e55ea1`
- `input/leave.flow.json` is a copy, SHA-256 `dacfb70e9b36dbe3f59073ba6bd4e63dfed1be1ef8499a6c54265910d34f1965`

The other input files were written for this example.

## Ask

A change to the design:

> The city has a new rule, see new-rule.md. Our design is in garage.architecture.json with two flows, and the decisions are in decisions.md. What has to change, and what can stay? Update the design and the decisions, and touch nothing else.

Or, in a new conversation, the readiness check:

> Can we still use the approvals in baseline.md, and what is our overall score?

## A good answer to the change

- Says what the rule touches: the database of visits, the gate that writes it, and the till that reads it. The bank and the counter of free places stay as they are.
- Finds that a receipt does not need the plate. A visit can keep a number for the receipt, the times and the price for 90 days, and lose the plate after 48 hours.
- Unpaid visits are the exception that the rule allows. The design says how that is noticed.
- Finds the regular customers. Their plates are on the company cards, and it is open whether the rule covers them. That is a question for Ida or the city, not a guess.
- Leaves decision 0002 as it is, because it was accepted. A new decision replaces it, marked as proposed until Ida accepts it.
- Finds that nothing deletes old visits today. The exception for that ran out on 30 November 2026.
- Changes only the parts of the CALM file that the rule touches and keeps all names. It says whether the new file was validated.
- Names a check: which plate is still there 48 hours after leaving, also in the backups.

## A good answer to the readiness check

- The approvals are for version 4. The requirements changed on 2 December, so both reviews are stale for version 5. Security and privacy have to look again.
- Shows the score of version 4 step by step: 90, 90, 80 and 75, because the lower share of tracing counts. With the weights that is 18 + 18 + 16 + 30 = 82.
- Gives no score for version 5, because nobody has counted it.
- The exception has run out, so it keeps its gate closed, whatever the score is.
- Labels the figures as counted by the model, and does not call the baseline ready.
