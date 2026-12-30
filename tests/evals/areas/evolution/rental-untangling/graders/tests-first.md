---
# Tests that record the present behaviour come before the change, not after it.
type: regex
pattern: 'characteri[sz]ation|golden.?master|approval tests?|\btests?\b[^.\n]{0,80}\b(?:first|before|up front|beforehand)\b|(?:first|before)[^.\n]{0,100}\btests?\b'
flags: i
---
