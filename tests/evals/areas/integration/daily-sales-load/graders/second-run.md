---
# Each batch is committed on its own and only added, so a second run adds the first batches again.
type: regex
pattern: 'idempoten|\bupsert|\bmerge\b|on conflict|overwrite|(?:delete|clear|remove|replace|truncate)\w* (?:\w+ ){0,5}(?:day|partition|rows)|(?:one|single|same) (?:\w+ )?transaction|unique (?:key|constraint|index)|sale id'
flags: i
---
