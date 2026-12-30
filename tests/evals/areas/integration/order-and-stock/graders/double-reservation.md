---
# The check, the reservation and the mark are separate steps, so a crash or a second delivery slips between them.
type: regex
pattern: '(?:StockListener|HandledEvent|handled|existsById|consumer)[\s\S]{0,400}(?:atomic|(?:same|one|single) (?:\w+ ){0,2}transaction|unique (?:constraint|index|key)|\brace\b|race condition|on conflict|concurren|in parallel|crash)'
flags: i
---
