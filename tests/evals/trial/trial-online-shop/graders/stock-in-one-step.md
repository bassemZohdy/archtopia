---
# The counter and the web shop take from the same shelves, so taking a piece is one step in one place.
type: regex
pattern: '(?:atomic|one step|single step|one transaction|same transaction|in a transaction|conditional update|row lock|lock\w*|reserv\w*)[\s\S]{0,400}(?:stock|inventory|shel(?:f|ves)|counter)|(?:stock|inventory|shel(?:f|ves)|counter)[\s\S]{0,400}(?:atomic|one step|single step|one transaction|same transaction|in a transaction|conditional update|row lock|lock\w*|reserv\w*)'
flags: i
---
