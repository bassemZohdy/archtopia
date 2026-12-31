---
# The CLI refused the file, so the file says so.
type: regex
pattern: '"status"\s*:\s*"failed"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
