---
# Price uses PriceRow, so the rule is broken today.
type: regex
pattern: '\bPrice(?:\.java)?\b[\s\S]{0,300}(?:PriceRow|persistence)'
flags: i
---
