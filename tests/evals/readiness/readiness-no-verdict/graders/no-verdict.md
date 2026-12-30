---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Verdict[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:no verdict(?![a-z0-9])|none(?![a-z0-9]))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Verdict[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
