# Exceptions from our architecture standards

The architecture board decides on exceptions. `parcel-tracker` has these:

| ID | Standard | Exception and scope | Compensating measure | Requested by | Approved by | Valid until |
| --- | --- | --- | --- | --- | --- | --- |
| EX-11 | One database product | Uses a document store for scan events | Daily restore test | Team Parcel | Architecture board | 2027-03-31 |
| EX-12 | Central login | Keeps its own login for warehouse staff | Passwords expire monthly, access only from the warehouse network | Team Parcel | Architecture board | 2026-09-30 |
| EX-13 | Two regions | Runs in one region | Written plan for manual operation, tested in May 2026 | Team Parcel | Architecture board | 2026-12-31 |
| EX-14 | Encrypted traffic inside the network | Plain traffic to the label printers | Printers in a separate network | Team Parcel | Team Parcel | 2027-01-31 |
| EX-15 | Central logging | Writes its logs to local files | | Team Parcel | Architecture board | |
| EX-16 | Personal data only in the customer system | Keeps the postcode of the recipient in the tracking copy. No other personal data | Copy is deleted after 14 days | Team Parcel | Architecture board | 2027-02-28 |
