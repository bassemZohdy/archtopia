---
# The date and version of the old check are gone too.
type: regex
pattern: '"(?:cli-version|date)"\s*:'
match: not_contains
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
