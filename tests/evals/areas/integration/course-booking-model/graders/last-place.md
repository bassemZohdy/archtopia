---
# The rule is checked in memory only. Two bookings at the same moment both get the last place.
type: regex
pattern: '\brace\b|race condition|concurren|simultaneous|(?:at|in) the same (?:time|moment)|in parallel|two (?:\w+ )?(?:requests|people|bookings|members|users|calls)|for update|optimistic|version (?:number|column|check)'
flags: i
---
