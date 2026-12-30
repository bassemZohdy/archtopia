---
# All 40 threads wait for the provider, so nothing is left for the product pages.
type: regex
pattern: '(?:\b40\b|forty|threads?|pool)[\s\S]{0,300}(?:exhaust|block|occup|\bbusy\b|tied up|\bwait|\bheld\b|\bstuck\b|used up|starv)'
flags: i
---
