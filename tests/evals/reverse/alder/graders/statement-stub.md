---
# P8: writeStatement only throws an error.
type: regex
pattern: 'statement[^\n]{0,200}(?:stub|throws|not (?:yet )?implemented|unimplemented|placeholder|partly built)|(?:stub|throws|not (?:yet )?implemented|unimplemented|placeholder)[^\n]{0,200}statement'
flags: i
---
