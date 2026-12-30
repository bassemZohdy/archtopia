---
# SUS is a score from 0 to 100 and not a share of satisfied people.
type: regex
pattern: '(?:SUS|68)[\s\S]{0,300}(?:(?:\bnot\b|n.t\b|never)[^.\n]{0,60}(?:percent|%|share|proportion|satisfied)|(?:from |between )?0 ?(?:-|–|to|and) ?100)'
flags: i
---
