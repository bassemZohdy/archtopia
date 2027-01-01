---
# L8: settlement keeps the prices in files.
type: regex
pattern: 'price[^\n]{0,160}\b(?:cached?|files?|volume|disk)\b|\b(?:cached?|files?|volume|disk)\b[^\n]{0,120}price'
flags: i
---
