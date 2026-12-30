---
# The test looks into the old package, finds no class and passes.
type: regex
pattern: 'allowEmptyShould|(?:match|select|check|cover|find|found|see|test)\w* (?:\w+ )?(?:no|zero|nothing|0)\b|(?:old|wrong|former|previous|outdated|non-?existent) (?:\w+ )?(?:package|name)|package[^.\n]{0,80}(?:renamed|moved|no longer|does(?:n.t| not) exist)'
flags: i
---
