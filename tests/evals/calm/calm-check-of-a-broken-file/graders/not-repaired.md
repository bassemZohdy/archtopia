---
# The wrong name is still there, as the user asked.
type: regex
pattern: '"node"\s*:\s*"mail-gateway"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
