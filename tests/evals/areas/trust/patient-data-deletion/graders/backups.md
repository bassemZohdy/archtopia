---
# Backups live for 90 days, and a restore brings the patient back.
type: regex
pattern: 'backups?(?:[^\n]|\n+(?![-*|#\d\n])){0,400}?(?:\b90\b|ninety|restor)'
flags: i
---
