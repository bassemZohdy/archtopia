---
# P10: only the README names the portal.
type: regex
pattern: 'portal[^\n]{0,200}\b(?:README|planned|no code|not (?:in|there|built|part)|missing|absent|elsewhere)|\b(?:README|planned|no code|missing|absent)\b[^\n]{0,200}portal'
flags: i
---
