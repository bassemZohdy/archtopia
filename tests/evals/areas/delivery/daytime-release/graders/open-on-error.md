---
# When the settings cannot be read, everybody gets the new checkout.
type: regex
pattern: '(?:catch|unavailable|unreachable|\bdown\b|outage|\bfail\w*|error|cannot be read)[\s\S]{0,200}(?:everyone|everybody|all customers|every customer|100 ?%|returns? `?true|fails? open)'
flags: i
---
