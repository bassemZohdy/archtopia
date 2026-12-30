---
# For the front desk a member trains, for accounting a member pays. One class mixes both.
type: regex
pattern: 'member[\s\S]{0,500}(?:two (?:\w+ )?(?:concepts|meanings|things|models|terms|roles|ideas|contexts)|bounded context|\bsplit\b|separate (?:concepts?|models?|class(?:es)?|types?|terms?|contexts?)|\bpayer\b|account ?holder|\btrainee\b|different (?:concepts|meanings|things))'
flags: i
---
