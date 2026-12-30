---
# A guard is proven by a planted violation, or at least fails when it finds no class.
type: regex
pattern: '(?:deliberate|known|planted?|on purpose|intentional|sample|test)\w*[\s\S]{0,80}(?:violat|\bfail)|violat\w+[\s\S]{0,60}(?:fixture|example|must fail|should fail)|(?:remove|drop|delete|without|set)[\s\S]{0,40}allowEmptyShould'
flags: i
---
