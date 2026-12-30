# Price service

Gives the price of an article to the web shop. It has run for a year without a problem.

- `GET /price?article=A-2093` gives one price.
- `GET /prices?articles=A-2093,A-0110` gives several.
- Some prices come from our own database, the others from a supplier.
- Head office changes about 200 prices every day at noon, directly in the database.
- Goal: 95 of 100 answers in under 100 ms.
