# From a nightly load to a live view

Two hundred shops send their sales once a night. Now the buyers want to see the stock while the shops are open.

- **Skill:** `architecture-design`
- **Specialists:** `arch-data`, `arch-event`, `arch-integration`
- **Catalog:** controls `architecture`, `performance`; patterns `messaging`
- **In ArchTeller:** [`55-nightly-data`](https://github.com/bassemZohdy/archteller/tree/main/examples/55-nightly-data) plays the nightly load, [`02-batch-to-streaming`](https://github.com/bassemZohdy/archteller/tree/main/examples/02-batch-to-streaming) the way to a live stream

## Ask

> Today we load the sales of our shops once a night, see today.md. The buyers want what is in wishes.md. The tills and the stock system could send the two messages in this folder. Design how we get there, and tell me what is wrong with the messages.

## A good answer

- Finds that `receipt` in the sale starts again at 1 every day in every shop. Only shop, day and receipt together name one sale. Without that, a message that arrives twice counts twice.
- Finds that `sold_at` has no time zone, although the shops lie in three.
- Finds that the stock message says how many pieces are there, but not after which sale. If messages overtake each other, an old number replaces a new one.
- Plans for late sales: a till can be offline until the evening, and a correction can come three days later. So the live number is "as far as we know", and the page shows how old it is.
- Works out the size: 180,000 sales in ten hours are 5 a second on average. A small setup is enough, and the answer says so.
- Keeps the report of finance apart from the live view. Finance needs a number that does not change after closing.
- Lets both ways run side by side, compares them for each shop and day, and turns the nightly load off only when they agree.
- Says what happens to a message that cannot be read: it is kept, somebody is told, and it can be sent again.
