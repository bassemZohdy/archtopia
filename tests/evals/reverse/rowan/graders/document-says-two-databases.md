---
# C2: the design document gives each service its own database, but both use one. All three have to stand close together.
type: regex
pattern: '(?:design\.md|design doc\w*|documentation)(?=[\s\S]{0,500}\b(?:own|separate|two|per.service|each service)\b[^\n]{0,60}databases?)(?=[\s\S]{0,500}\b(?:shar(?:e|es|ed|ing)|same|one|single|both)\b[^\n]{0,60}(?:databases?|tables?|instance))|\b(?:own|separate|two|per.service|each service)\b[^\n]{0,60}databases?(?=[\s\S]{0,300}(?:design\.md|design doc\w*|documentation))(?=[\s\S]{0,500}\b(?:shar(?:e|es|ed|ing)|same|one|single|both)\b[^\n]{0,60}(?:databases?|tables?|instance))|\b(?:shar(?:e|es|ed|ing)|same|one|single|both)\b[^\n]{0,60}(?:databases?|tables?|instance)(?=[\s\S]{0,400}(?:design\.md|design doc\w*|documentation))(?=[\s\S]{0,500}\b(?:own|separate|two|per.service|each service)\b[^\n]{0,60}databases?)'
flags: i
---
