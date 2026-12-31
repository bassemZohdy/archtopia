---
# The mark gives the reason.
type: regex
pattern: '"reason"\s*:\s*"[^"]{8,}"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
