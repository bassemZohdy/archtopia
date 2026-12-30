# Lunch orders

About 40 people in our office order lunch here until 10:30. I build and run it alone. All orders are in one SQLite file. That is enough, and another database is not planned.

## Next steps

- A page with today's orders
- CQRS: one database for writing, one for reading, and a job that copies the orders over
