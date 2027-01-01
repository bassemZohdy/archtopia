---
# No control without evidence.
type: regex
pattern: '"requirement-url"'
match: not_contains
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
