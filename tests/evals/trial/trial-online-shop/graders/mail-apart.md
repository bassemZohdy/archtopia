---
# A slow mail service does not stop a sale.
type: regex
pattern: '(?:mail)[\s\S]{0,400}(?:queue|outbox|asynchron\w*|background|worker|later|retr\w+|separate\w*)|(?:queue|outbox|asynchron\w*|background|worker)[\s\S]{0,400}mail'
flags: i
---
