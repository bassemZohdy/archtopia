---
# The nightly job adds and updates, but never deletes.
type: regex
pattern: 'reporting(?:[^\n]|\n+(?![-*|#\d\n])){0,400}?(?:\bnot\b|never|n.t\b|stays?\b|remains?\b|\bstill\b|\bleft\b|only adds|no delet)'
flags: i
---
