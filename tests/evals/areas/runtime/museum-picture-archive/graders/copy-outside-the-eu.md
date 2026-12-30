---
# The second copy of all pictures goes to the United States.
type: regex
pattern: 'outside (?:of )?(?:the )?(?:EU\b|Europe)|(?:us-east-1|Virginia|United States|\bUSA\b|\bthe U\.?S\b)[\s\S]{0,300}(?:\bnot\b|n.t\b|violat|\bbreaks?\b|\bfails?\b|instead|inside the EU|in the EU)|(?:not met|not fulfilled|\bno\b|violat\w*|\bbreaks?\b|\bfails?\b)[^\n]{0,250}(?:us-east-1|Virginia|United States|\bUSA\b|\bthe U\.?S\b)'
flags: i
---
