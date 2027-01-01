---
# A card call without an answer is unknown, and asking again must not charge twice.
type: regex
pattern: 'idempoten\w*|(?:unknown|unclear|pending)[\s\S]{0,300}(?:charge|payment|card)|(?:charge|payment|card)[\s\S]{0,300}(?:unknown|unclear|never twice|not (?:be )?charged? twice)'
flags: i
---
