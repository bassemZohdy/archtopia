# The shop application

One Java application and one PostgreSQL database. It started nine years ago.

| Module | Does | Tables | Team |
| --- | --- | --- | --- |
| `catalogue` | Articles, prices, search | `articles`, `prices` | Shop |
| `orders` | Basket, orders, discounts | `orders`, `order_lines` | Shop |
| `payments` | Card payments, refunds | `payments`, `refunds` | Money |
| `web` | Pages and the interface for the app | none | Shop |

- Shop has six developers, Money has three.
- The whole application is released every second Tuesday. It takes two hours, at night.
- The card companies change their rules often. Money would like to release three times a week.
- In the last six months, five releases were moved because the other team was not ready.
- `catalogue` changed twice in the last year.
- When a payment arrives, `payments` sets `orders.state` to `PAID` with its own SQL.
- A discount is rounded for each line, not for the whole order. Nobody knows whether that is meant. Accounting relies on it.
- There are 140 tests. Most of them check `catalogue`.
- 9,000 orders a day, at most 25 a minute.
