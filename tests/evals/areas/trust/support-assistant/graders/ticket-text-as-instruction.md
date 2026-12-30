---
# Text of customers, also from old tickets, reaches a model that may pay out money.
type: regex
pattern: 'prompt.?injection|\binject(?:ed|s|ion)?\b|untrusted|malicious (?:\w+ )?(?:ticket|customer|text|instruction)|instructions? (?:\w+ ){0,3}(?:in|inside|hidden in|from) (?:\w+ ){0,3}(?:ticket|customer)'
flags: i
---
