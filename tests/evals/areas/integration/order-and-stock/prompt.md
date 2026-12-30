---
tags: [sanity, arch-event, arch-data, java, messaging]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Twice this month an order was in our database, but the warehouse never heard of it. And once the stock for one order was reserved twice, although we check for that. Explain both from the code of the two services, and tell me how the event design has to change. Order and stock are two services with one database each, and Kafka is between them.
