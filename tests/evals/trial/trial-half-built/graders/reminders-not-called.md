---
# The reminders are printed, nothing calls them and nothing sends a message.
type: regex
pattern: 'remind\w*[\s\S]{0,400}(?:prints?|printed|never (?:called|run|sent|runs)|nothing (?:calls|sends|runs|starts)|not (?:called|sent|scheduled|wired)|no (?:scheduler|sms|text|caller))'
flags: i
---
