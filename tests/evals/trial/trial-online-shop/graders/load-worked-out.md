---
# 4,000 orders in four hours are about 17 a minute, or 1,000 an hour. Later twice as much.
type: regex
pattern: '(?:\b1[67](?:[.,]\d+)?|\b3[34](?:[.,]\d+)?) (?:orders )?(?:a|per|\/) ?min|\b(?:1[,. ]?000|2[,. ]?000) (?:orders )?(?:an|per|\/) ?h|\b0[.,](?:28|3|55|56|6)\d* (?:orders )?(?:a|per|\/) ?s|orders?\/(?:min|h|s)'
flags: i
---
