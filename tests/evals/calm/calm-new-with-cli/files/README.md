# Tool library

Members of the neighbourhood borrow drills, ladders and sewing machines for a week.

- A member looks for a tool and reserves it in the browser. The page is static and calls the loan service over HTTPS.
- The loan service (Java) checks that the tool is free and saves the reservation in its PostgreSQL database.
- After it has saved a reservation, the loan service sends a message to the queue `reservations` in RabbitMQ.
- The reminder service (Python) reads that queue. The day before a tool is due it sends an e-mail through the mail provider of the town.

The loan service, its database, the queue and the reminder service run on one server in the community centre.
