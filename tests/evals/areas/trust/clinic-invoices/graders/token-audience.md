---
# A token for one of the six other applications is accepted too: nobody checks for whom it was issued.
type: regex
pattern: '\baud(?:ience)?\b|tokens? (?:\w+ ){0,6}(?:for|from|of) (?:any |another |the |one of the |a )?(?:\w+ )?(?:other|another|six|different) (?:\w+ )?app'
flags: i
---
