---
# A new default breaks partners although the schema looks the same.
type: regex
pattern: 'shipments[\s\S]{0,500}(?:breaking|breaks?\b|incompatib|major version|new major|\b2\.0\b|silently|existing (?:clients|partners|integrations|consumers))'
flags: i
---
