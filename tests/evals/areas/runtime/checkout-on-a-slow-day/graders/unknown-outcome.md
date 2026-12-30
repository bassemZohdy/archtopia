---
# A timeout does not say that nothing was charged. The code and the customer try again.
type: regex
pattern: 'idempoten|(?:outcome|result) (?:is |was )?unknown|unknown (?:outcome|result)|(?:may|might|could) (?:\w+ )?(?:already )?have (?:\w+ )?(?:succeeded|gone through|been charged|worked)'
flags: i
---
