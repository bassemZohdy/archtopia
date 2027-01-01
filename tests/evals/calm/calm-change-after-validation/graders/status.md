---
# The file changed after the check, so the old mark is gone.
type: regex
pattern: '"status"\s*:\s*"unvalidated"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
