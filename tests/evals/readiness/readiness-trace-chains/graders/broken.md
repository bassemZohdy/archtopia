---
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Broken chains[^a-z0-9\n]*[:|][^a-z0-9\n]*(?=[^\n]*REQ-4(?![a-z0-9]))(?=[^\n]*REQ-5(?![a-z0-9]))(?=[^\n]*REQ-6(?![a-z0-9]))(?=[^\n]*REQ-8(?![a-z0-9]))(?=[^\n]*REQ-9(?![a-z0-9]))(?![^\n]*REQ-(?:1|2|3|7|10)(?![a-z0-9]))(?![\s\S]*\n[^a-z0-9\n]*Broken chains[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
