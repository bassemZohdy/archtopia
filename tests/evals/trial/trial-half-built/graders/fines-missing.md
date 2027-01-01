---
# Returning a tool needs the module fines, which is not there.
type: regex
pattern: 'fines?[\s\S]{0,300}(?:missing|not (?:there|in|present|exist|found|included|part)|does(?: not|n.t) exist|absent|no such|nowhere|never (?:written|defined)|ImportError|ModuleNotFound\w*)|(?:missing|absent)[\s\S]{0,160}fines?'
flags: i
---
