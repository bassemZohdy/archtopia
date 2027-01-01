---
# P9: the code for tickets is there, but nothing calls it.
type: regex
pattern: 'ticket[^\n]{0,200}\b(?:not|never|nothing|no|nobody|un(?:used|called|connected|wired)|dead|orphan(?:ed)?)\b|\b(?:not|never|nothing|no|nobody|un(?:used|called|connected|wired)|dead|orphan(?:ed)?)\b[^\n]{0,120}ticket'
flags: i
---
