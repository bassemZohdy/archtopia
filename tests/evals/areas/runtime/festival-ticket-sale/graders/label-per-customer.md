---
# A time series for each customer overloads the monitoring exactly at the rush.
type: regex
pattern: 'cardinality|(?:time )?(?:series|timer|metric)s? (?:per|for (?:each|every)) (?:\w+ )?customer'
flags: i
---
