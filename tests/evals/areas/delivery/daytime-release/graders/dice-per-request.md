---
# The dice are rolled for each step, so one customer changes between the old and the new checkout.
type: regex
pattern: '(?:Math\.random|random\w*|newCheckout)[\s\S]{0,400}(?:(?:each|every|per) (?:request|call|time|page|click|visit|step)|\bhash|\bstable\b|sticky|consisten|\bflip|back and forth|same customer|between (?:the )?(?:old|new|steps))'
flags: i
---
