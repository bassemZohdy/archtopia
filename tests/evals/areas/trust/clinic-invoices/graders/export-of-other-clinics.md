---
# The export never checks the clinic, although the route for one invoice does.
type: regex
pattern: '(?:export|IDOR|BOLA)[\s\S]{0,400}(?:(?:other|another|any|different|foreign|wrong|every) (?:\w+ )?(?:clinic|tenant)|cross.(?:clinic|tenant)|(?:\bno|not|never|without|missing|lacks?|omits?)\b[^.\n]{0,80}(?:clinic|tenant))'
flags: i
---
