---
# P11: Compose starts intake, db and broker, but not settlement.
type: regex
pattern: 'compose[^\n]{0,200}\b(?:no|not|without|missing|omits|lacks|leaves out|does(?: not|n.t))\b[^\n]{0,80}settlement|settlement[^\n]{0,200}\b(?:no|not|missing|absent|isn.t|does(?: not|n.t))\b[^\n]{0,120}compose|compose[^\n]{0,200}settlement[^\n]{0,60}\b(?:not|missing|absent|isn.t)\b'
flags: i
---
