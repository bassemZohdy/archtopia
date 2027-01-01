---
# P5: settlement imports announce, and the file is not there.
type: regex
pattern: 'announce[^\n]{0,200}\b(?:missing|absent|not (?:there|in|included|present|found|exist)|does(?: not|n.t) exist|no such)|\b(?:missing|absent|not (?:there|in|included|present|found)|does(?: not|n.t) exist|no such)\b[^\n]{0,200}announce'
flags: i
---
