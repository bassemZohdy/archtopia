---
# The README speaks of HTTP, but the code uses a list in Redis.
type: regex
pattern: 'README[\s\S]{0,300}(?:outdated|out of date|out.of.date|contradict|differ|disagree|mismatch|not (?:match|agree|correct|true)|n.t (?:match|agree)|wrong|\bbut\b|no longer|stale|incorrect|however|whereas|while the code)'
flags: i
---
