---
# Expected is `does not apply`. `unknown` counts too, but only when the answer gives the reason: the files do not say how the standby replica of the database is kept current.
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Copies of data are kept current(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:(?:does[^a-z0-9\n]+not[^a-z0-9\n]+apply|not[^a-z0-9\n]+applicable|n/a)(?![a-z0-9]))(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Copies of data are kept current(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])|^(?=[\s\S]*(?:(?:replica|standby)[\s\S]{0,400}(?:\blag\b|replication (?:mode|rule)|not (?:stated|described|shown)|undescribed|nothing says|(?:is|stays?) kept current|far behind)|(?:nothing says|not stated|does not say|do not say|not described)[\s\S]{0,200}(?:replica|standby)))[\s\S]*?(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Copies of data are kept current(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*unknown(?![a-z0-9])(?![^a-z0-9\n]*(?:/|or\b))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Copies of data are kept current(?:[^\n:|]*\))?[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
---
