---
# Nothing depends on old-export and it uses nothing, so the value is not defined.
type: regex
pattern: 'old-export[^\n]{0,120}(?:undefined|not defined|\bn/?a\b|no value|unknown|can(?:no|.)t|not calculable|0 ?\/ ?0)'
flags: i
---
