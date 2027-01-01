---
# Extending a loan only raises an error.
type: regex
pattern: 'exten[ds]\w*[\s\S]{0,300}(?:NotImplemented\w*|not (?:yet )?(?:built|implemented|written|finished)|planned|stub|raises|placeholder|unfinished|error)'
flags: i
---
