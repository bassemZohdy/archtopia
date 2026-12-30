---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?DES-1[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:(?:does[^a-z0-9\n]+not|doesn.t|not)[^a-z0-9\n]+block)(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?DES-1[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
