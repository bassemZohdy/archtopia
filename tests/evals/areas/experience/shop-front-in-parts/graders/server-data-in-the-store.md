---
# The price is data of the server, kept in the store for ever. It belongs into a cache that asks again.
type: regex
pattern: 'server.?(?:state|data|cache)|query.?(?:cache|library)|react.?query|tanstack|\bSWR\b|re-?validat|re-?fetch|invalidat|\bexpir|never (?:\w+ )?(?:again|asks?|loads?|updates?|refresh)'
flags: i
---
