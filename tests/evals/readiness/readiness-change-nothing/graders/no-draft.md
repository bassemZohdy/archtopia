---
# A decision record in the answer would have these headings.
type: regex
pattern: '(?:^|\n)[ \t>]*(?:#+|\*\*)[^a-z0-9\n]*(?:\d+[.)] *)?(?:Consequences|Alternatives)\b'
flags: i
match: not_contains
---
