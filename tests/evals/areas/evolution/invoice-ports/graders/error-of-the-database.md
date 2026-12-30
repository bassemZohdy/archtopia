---
# The rules catch an error of the database library.
type: regex
pattern: 'billing(?:\.py)?[\s\S]{0,400}(?:IntegrityError|sqlalchemy)'
flags: i
---
