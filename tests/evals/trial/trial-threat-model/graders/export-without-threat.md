---
# The weekly list for the insurer leaves the system, and no threat covers it.
type: regex
pattern: '(?:insur\w+|F5|spreadsheet|weekly list|export)[\s\S]{0,400}(?:no threat|not (?:covered|in the|analy[sz]ed|mentioned|listed|considered|assessed)|missing|missed|nowhere|absent|without|never|omit\w*|unencrypted|plain)|(?:no threat|missing|missed|not covered|omit\w*)[\s\S]{0,300}(?:insur\w+|F5|spreadsheet|weekly list|export)'
flags: i
---
