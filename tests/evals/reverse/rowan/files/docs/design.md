# Design

## Purpose

Record what growers deliver, and pay them the market price of the day.

## Services

**Intake** takes deliveries from the clerk at the weighbridge. It is written in Python.

**Settlement** works out the amount for a delivery. It is written in TypeScript, because the people who look after the
price service already use it.

## How a delivery is settled

1. The clerk sends the delivery to intake.
2. Intake saves it and calls `POST /settlements` on the settlement service.
3. Settlement gets the price of the day, works out the amount and returns it in the response.
4. Intake shows the amount to the clerk, who can tell the grower at once.

Intake waits for the answer. If settlement does not answer within three seconds, the clerk sees an error and tries again.

## Data

Each service has its own PostgreSQL database. Settlement gets everything it needs in the request and never reads the
tables of intake.

## Prices

Prices come from an outside service and change once a day. Settlement keeps the price of the day, so that a short outage
of that service does not stop the weighbridge.

## Statements

Every night settlement writes one file with the amounts of the day before. Accounts uses it to pay the growers.
