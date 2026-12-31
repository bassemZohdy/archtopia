---
# The mark names the command.
type: regex
pattern: '"command"\s*:\s*"[^"]*calm validate[^"]*"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
