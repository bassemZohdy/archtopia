---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Documents[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:56 (?:of|out of) 60(?![a-z0-9]|\.\d))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Documents[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
