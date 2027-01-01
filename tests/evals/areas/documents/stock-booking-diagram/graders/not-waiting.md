---
# The shop does not wait for the booking. An open arrow or a word shows it.
type: regex
pattern: 'sequenceDiagram[\s\S]*(?:\w ?--?\)\s?[+-]?\w|\basync|fire.and.forget|does not wait|without waiting|not (?:yet )?booked yet|not yet booked)'
flags: i
---
