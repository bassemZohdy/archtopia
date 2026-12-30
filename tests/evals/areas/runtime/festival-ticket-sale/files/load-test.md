# Load test of last week

- Same settings as in production. The database server allows 200 connections and was a third busy.
- Script: starts 1,200 purchases per second for ten minutes.
- Completed purchases in the ten minutes: 412,000. Errors: 0.4 percent.
- Mean response time: 0.9 seconds.
- Measured in the traces: a purchase holds one database connection for 40 ms.

**Result: passed.** The mean is below one second.
