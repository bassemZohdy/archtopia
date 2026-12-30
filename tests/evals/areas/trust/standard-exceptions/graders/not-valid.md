---
# EX-12 has expired, the team approved EX-14 itself, EX-15 has no end and no measure. EX-11 and EX-13 are fine.
type: regex
pattern: '^\W*Blocked\b(?=[^\n]*EX-12)(?=[^\n]*EX-14)(?=[^\n]*EX-15)(?![^\n]*EX-1[13])'
flags: im
---
