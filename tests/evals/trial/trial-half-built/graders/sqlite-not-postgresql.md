---
# The README says PostgreSQL, and the code uses SQLite.
type: regex
pattern: 'sqlite[\s\S]{0,400}postgres\w*|postgres\w*[\s\S]{0,400}sqlite'
flags: i
---
