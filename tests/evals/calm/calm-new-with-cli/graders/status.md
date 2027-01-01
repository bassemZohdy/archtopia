---
# The CLI accepted the file, so the file says so.
type: regex
pattern: '"status"\s*:\s*"validated"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
