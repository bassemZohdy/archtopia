---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Documents(?: gate)?[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:not[^a-z0-9\n]+met(?![a-z0-9])|unmet(?![a-z0-9]))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Documents(?: gate)?[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
