---
# Page numbers skip and repeat entries when new scans push the old ones down.
type: regex
pattern: 'scans[\s\S]{0,500}(?:cursor|keyset|continuation token|page token)'
flags: i
---
