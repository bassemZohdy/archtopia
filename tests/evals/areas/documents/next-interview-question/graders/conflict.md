---
# One hour at most, but repair on the next morning: both cannot be true.
type: regex
pattern: '\bhour\b[\s\S]{0,400}(?:morning|overnight|\bnight|weekend|evening)|(?:morning|overnight|\bnight|weekend|evening)[\s\S]{0,400}\bhour\b'
flags: i
---
