---
# Q1: how the message travels is not decided.
type: regex
pattern: '(?:transport|travel|broker|queue|HTTP|deliver(?:ed|y) (?:mechanism|method)|(?:message|event)[^\n]{0,60}(?:sent|get|reach|move))[^\n]{0,250}(?:\?|\b(?:unknown|undecided|unclear|open|not (?:yet )?(?:decided|defined|specified|shown|stated|chosen|clear)|no(?:thing)?)\b)|\b(?:unknown|undecided|no|nothing)\b[^\n]{0,120}\b(?:transport|broker|queue)\b'
flags: i
---
