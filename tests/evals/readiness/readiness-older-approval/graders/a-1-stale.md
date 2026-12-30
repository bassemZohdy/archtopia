---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?(?:Approval )?A-1[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:stale(?![a-z0-9]))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?(?:Approval )?A-1[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
