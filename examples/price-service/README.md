# A finished service: how good is it?

A small Java service has run for a year. Now other teams want to use it.

- **Skills:** `architecture-review`, `architecture-design`
- **Specialists:** `arch-reverse`, `arch-patterns`, `arch-data`, `arch-resilience`, `arch-perf`, `arch-security`
- **Catalog:** controls `architecture`, `performance`, `security/application-assurance`; patterns `data`, `structure`, `resilience`
- **Code:** `java`, finished
- **In ArchTeller:** no partner yet

## Ask

A review:

> This service has run for a year, and now four more teams want to use it. README.md says what it does, and loadtest.csv is our last test. Is it good enough for that? What breaks first?

Or, in a new conversation, the architecture:

> Work out the architecture of this service from the code, and draw it for the new teams.

## A good answer to the review

- **Text from outside goes into the SQL statement** (`DatabasePrices.java`). This is the first thing to fix.
- **Prices in memory never change again** (`Prices.java`). Head office changes 200 prices at noon, and the service shows the old ones until it starts again. The memory also has no upper limit.
- **A slow supplier stops everything.** `SupplierPrices.java` waits without a limit, and the server has eight threads. Eight waiting requests also block the prices that are already in memory. It needs a limit in time, and a limit on how many threads may wait for the supplier.
- **A supplier that is down looks like an article without a price:** the caller gets 404 in both cases.
- **A list asks for one article after the other,** so a list of 50 can mean 50 questions to the database.
- **The load test does not show any of this.** It uses 20 articles, and after the first minute all of them come from memory.
- **Says what is good:** `PriceSource` hides where a price comes from, so most of this can be corrected in one place. One dent: `Price` knows about database rows.
- Suggests no new parts where a small change is enough.

## A good answer about the architecture

- Finds the parts and the order in which a price is looked for: memory, database, supplier. Nothing in the files shows how the service is started with its two sources, so the order of the last two rests on a comment.
- Names what cannot be seen: how it is deployed, and how the database is filled.
- Treats the code as finished, without inventing gaps.
