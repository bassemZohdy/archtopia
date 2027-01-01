---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?The response time was measured(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:unknown(?![a-z0-9])|fail(?:ed|s)?(?![a-z0-9]))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?The response time was measured(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
