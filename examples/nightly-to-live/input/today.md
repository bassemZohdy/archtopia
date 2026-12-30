# The nightly load

1. After closing, each of our 200 shops puts one file with its sales into the inbox.
2. At 02:00 a check reads the files. Rows that make no sense are held back, and the data team corrects them.
3. The load writes the good rows into the sales store. If it stops halfway, it starts again from the first shop and replaces what is there.
4. At 05:10 the morning report is ready. Finance closes the day with it.

- About 900 sales for each shop and day, between 9 and 19 o'clock local time.
- The shops lie in three time zones.
- When a till has no connection, it goes on selling and sends everything later, at the latest in the evening.
- A wrong sale can be corrected within three days. The correction is a sale with a negative number of pieces.
- The team has two people. They look after the sales store too.
