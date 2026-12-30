# Online shop: from an idea to a design

A family business wants to sell its garden tools online. It has a brief, and the brief has gaps.

- **Skill:** `architecture-design`
- **Specialists:** `arch-interview`, `arch-ddd`, `arch-data`, `arch-api`, `arch-decision`, `arch-diagrams`
- **Catalog:** controls `architecture`; patterns `messaging`
- **In ArchTeller:** [`45-calm-shop`](https://github.com/bassemZohdy/archteller/tree/main/examples/45-calm-shop) plays a shop of this kind from its CALM file

## Ask

> We want to sell our garden tools online, and the brief is in brief.md. Ask me first what you really need to know. Then design the architecture, write down the big decisions, draw it, and give me the design as a CALM file too.

## If it asks

| About | Answer |
| --- | --- |
| Times when the shop is down | One hour in the evening is fine. On a Saturday morning in spring it is not |
| When the card is charged | When the parcel leaves. The first page of the brief is right, the last one is old |
| Returns | Within 30 days, by mail. Nadia handles them by hand in the first year |
| Countries | Only our own, for now |
| Anything else | "We do not know yet." The answer should stay open in the design |

## A good answer

- Asks a few questions before it designs, and finds the two places where the brief contradicts itself: "never down" against nobody on call, and the two moments for charging the card.
- Works out the size: 4,000 orders in four hours are about 17 a minute. That needs no cluster and no split into many services. Four developers and 1,200 EUR a month do not allow one either.
- Keeps two buyers from getting the last spade: the counter and the web shop take from the same stock, so taking a piece has to be one step in one place.
- Treats a card call without an answer as unknown, not as failed, and can ask again without charging twice.
- Sends mails apart from the order, so that a slow mail service does not stop a sale.
- Writes a few decisions with the options that lost, and marks them as proposed. Nobody has accepted them yet.
- Lists what is still open, such as how long customer data is kept.
- Uses the same names in the text, the diagram and the CALM file, and says whether the file was validated.
