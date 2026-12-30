---
# Five silent retries turn an unstable test into a green one.
type: regex
pattern: '(?:retr(?:y|ies|ied)|five|\b5\b)[\s\S]{0,300}(?:\bhid|mask|conceal|flak|unstable|swallow|cover up|unnoticed)'
flags: i
---
