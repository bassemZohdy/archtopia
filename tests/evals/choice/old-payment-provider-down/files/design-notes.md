# Design notes: ticket shop

- One web application takes orders, payments and refunds. It runs on one server, and a second one stands by.
- All data is in one PostgreSQL database: customers with name, address and date of birth, orders, tickets.
- An order calls the payment provider and waits for the answer. Then it writes the order and sends the email.
- Every page of an event counts the free seats with a query over all tickets of that event.
- Staff log in with a shared account. Backups run every night to a disk in the same building.
- We expect about 200 orders a day, and far more in the first minutes of a popular sale.
