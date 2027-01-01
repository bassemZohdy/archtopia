---
# Nobody ran the CLI, so the file says so.
type: regex
pattern: '"status"\s*:\s*"unvalidated"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
