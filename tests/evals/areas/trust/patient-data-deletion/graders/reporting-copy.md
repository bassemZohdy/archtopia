---
# The nightly job adds and updates, but never deletes.
type: regex
pattern: 'reporting[\s\S]{0,300}(?:\bnot\b|never|n.t\b|stays?\b|remains?\b|\bstill\b|\bleft\b|only adds|no delet)'
flags: i
---
