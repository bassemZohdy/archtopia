---
# C1: the design document describes a call over HTTP, but the code sends messages. All three have to stand close together.
type: regex
pattern: '(?:design\.md|design doc\w*|documentation)(?=[\s\S]{0,500}(?:/settlements|HTTP|synchronous\w*|waits))(?=[\s\S]{0,500}\b(?:messages?|events?|queue|asynchron\w*|RabbitMQ|publish\w*|delivery\.recorded))|(?:/settlements|HTTP|synchronous\w*|waits)(?=[\s\S]{0,300}(?:design\.md|design doc\w*|documentation))(?=[\s\S]{0,500}\b(?:messages?|events?|queue|asynchron\w*|RabbitMQ|publish\w*|delivery\.recorded))|\b(?:messages?|events?|queue|asynchron\w*|RabbitMQ|publish\w*|delivery\.recorded)(?=[\s\S]{0,400}(?:design\.md|design doc\w*|documentation))(?=[\s\S]{0,500}(?:/settlements|HTTP|synchronous\w*|waits))'
flags: i
---
