---
# Old pods, and release 6 after a way back, still read the old column.
type: regex
pattern: '(?:V7|migrat|renam|full_name)[\s\S]{0,400}(?:old (?:pods?|version|code|image|instances?|release)|previous (?:image|version|release)|release 6|roll(?:ing)?.?back|expand|backward|both (?:versions|names|columns)|compatib)'
flags: i
---
