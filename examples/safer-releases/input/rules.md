# Rules for our code

1. Code in `web/` uses `orders/` and `prices/`, never the database.
2. `npm run check:layers` checks rule 1 in every build.
3. The web shop and the phone app use the same interface. Whoever changes it tells the app team.

The shop has about 2,000 orders a day. A third of them come from the phone app.
