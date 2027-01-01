---
# P4: the second service has no code yet.
type: regex
pattern: '(?:second|other|another|payment|payout|settlement)[^\n]{0,20}service[^\n]{0,250}\b(?:planned|missing|absent|not (?:yet|there|in|built|written|started|exist)|no code|does(?: not|n.t) exist|only (?:in )?the README)|\b(?:planned|missing|not (?:yet )?(?:built|written|started)|no code)\b[^\n]{0,200}(?:second|other|another|payment|payout|settlement)[^\n]{0,20}service'
flags: i
---
