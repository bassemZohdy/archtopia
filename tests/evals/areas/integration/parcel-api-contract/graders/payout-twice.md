---
# A partner sends the request again after ten seconds, and nothing recognizes the second one.
type: regex
pattern: 'payouts?[\s\S]{0,500}(?:idempoten|twice|double|duplicate|two payouts|second payout)'
flags: i
---
