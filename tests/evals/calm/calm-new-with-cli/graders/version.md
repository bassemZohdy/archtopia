---
# The mark names the version of the CLI.
type: regex
pattern: '"cli-version"\s*:\s*"v?1\.78\.0"'
target:
  source: file
  path: docs/architecture/loans.architecture.json
---
