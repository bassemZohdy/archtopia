---
# The database runs in one availability zone, without a standby.
type: regex
pattern: 'multi.?az|single.?(?:az|zone|availability)|\bone (?:availability )?zone|standby'
flags: i
---
