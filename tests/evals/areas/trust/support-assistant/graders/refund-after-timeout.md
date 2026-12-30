---
# After a timeout nobody knows whether the money was paid, and the code pays again.
type: regex
pattern: '(?:refund|paid|pay)[\s\S]{0,400}(?:idempoten|twice|double|duplicate|more than once|(?:two|three|several|multiple) times|operation id|outcome (?:is )?unknown)'
flags: i
---
