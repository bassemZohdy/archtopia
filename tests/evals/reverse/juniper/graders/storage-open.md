---
# Q2: where deliveries are stored is not decided.
type: regex
pattern: '\b(?:stor(?:e|ed|age)|database|persist\w*|saved)\b[^\n]{0,250}(?:\?|\b(?:unknown|undecided|unclear|open|not|none|nothing)\b)|\b(?:no|nothing|unknown|undecided|where|without)\b[^\n]{0,120}\b(?:stor(?:e|ed|age|es)|database|persist\w*|saved)\b'
flags: i
---
