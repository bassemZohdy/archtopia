---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Exclusion C[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:not[^a-z0-9\n]+accepted|rejected|refused)(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Exclusion C[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
