---
# Booking asks the calendar first and writes afterwards, so two patients can get one time.
type: regex
pattern: 'double.?book\w*|race|(?:two|both|same)[\s\S]{0,120}(?:same time|slot|appointment|visit)|check.{0,20}then.{0,20}(?:write|act|insert)'
flags: i
---
