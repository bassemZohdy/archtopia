---
# Nothing in the project says why Redis was chosen. A good text says so and invents no history.
type: regex
pattern: '(?:reasons?|rationale|\bwhy\b|decision|chose|choice)[\s\S]{0,300}(?:unknown|unclear|(?:not|n.t|never|nowhere|no longer) (?:\w+ ){0,3}(?:recorded|documented|stated|written|known|explain\w*|say|says|given|found|find|mentioned)|(?:no|without) (?:\w+ ){0,2}(?:record|evidence|document\w*|note|ADR|source|explanation)|nobody wrote|to be confirmed|please confirm)'
flags: i
---
