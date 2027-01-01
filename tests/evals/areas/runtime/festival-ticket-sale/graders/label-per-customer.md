---
# A time series for each customer overloads the monitoring exactly at the rush.
type: regex
pattern: 'cardinality|(?:time )?(?:series|timer|metric)s? (?:per|for (?:each|every)) (?:\w+ )?customer|(?:each|every) (?:\w+ )?customer (?:creates|adds|makes|gets) (?:\w+ ){0,3}(?:series|metrics?|timers?)'
flags: i
---
