---
# After four deliveries the message lies in the queue for parked messages. That is where people on call have to look.
type: regex
pattern: 'sequenceDiagram[\s\S]*(?:\bpark|dead.?letter|\bDLQ\b)'
flags: i
---
