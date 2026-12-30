---
# When the second write fails, only a log line says so. Nobody has compared the two databases.
type: regex
pattern: 'reconcil|compar(?:e|es|ed|ing|ison) (?:\w+ ){0,3}(?:both|the|two|counts?|totals?|rows|all|old|every|databases)|\bdrift|diverg|(?:verify|check)\w* (?:\w+ ){0,3}(?:both|two) databases|(?:swallow|ignor|silent|only log)\w*'
flags: i
---
