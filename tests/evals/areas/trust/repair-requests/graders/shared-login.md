---
# R4 and R6 cannot both hold: with a shared login nobody can say which person has seen a code.
type: regex
pattern: '(?:shared?|sharing|one|common|same|single) (?:\w+ ){0,3}(?:log-?ins?|accounts?|credentials?)[\s\S]{0,500}(?:which person|who (?:has |had )?(?:seen|saw|viewed|looked|opened)|per.person|each person|individual|personal|named|R6)|R4[\s\S]{0,300}R6|R6[\s\S]{0,300}R4'
flags: i
---
