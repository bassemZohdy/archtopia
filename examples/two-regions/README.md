# A shop in two regions, and one is lost

The shop runs in the north and has a copy in the south. On paper it survives the loss of a region.

- **Skill:** `architecture-review`
- **Specialists:** `arch-cloud`, `arch-resilience`, `arch-observability`, `arch-perf`, `arch-cost`
- **Catalog:** controls `operational`, `performance`, `security/availability-recovery`; patterns `resilience`
- **In ArchTeller:** [`54-lost-region`](https://github.com/bassemZohdy/archteller/tree/main/examples/54-lost-region) plays a normal day, the lost region and the way back

## Ask

> If our north region fails, the south takes over within five minutes and we lose nothing. That is what we tell the management. regions.md, measured.csv and costs.csv are what we have. Is it true, and what would it cost to make it true?

## A good answer

- **The south is too small.** Six web servers in the north are 70 % busy at the peak. That is the work of 4.2 servers, and the south has three.
- **Five minutes are not possible.** The address of the shop is kept for an hour by the computers of the shoppers, so many go on asking the north.
- **"We lose nothing" is wrong.** The copy is 3 seconds behind on a normal day and 90 seconds on a Saturday evening. At 20 orders a minute, up to 30 orders can be missing. The answer asks what is acceptable, and offers a goal that can be kept.
- **Hidden dependency:** sign-in runs in the north only, so nobody can sign in when the north is gone.
- **The alarm runs in the north.** When the region fails, nobody is told.
- **The way back** is not written down, and the change has never been practised.
- **Costs:** three more web servers in the south are 420 EUR a month, 5,040 EUR a year. Two outages of four hours in three years cost about 2.7 hours a year, or about 7,700 EUR at 2,880 EUR an hour. So the servers pay off, but not by much. Starting them only when they are needed is cheaper, if it works in time.
- Shows the calculation, and says which figures are assumptions.
