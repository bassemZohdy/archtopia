---
# Each entry holds the whole patient, also the entry about the deletion itself, for seven years.
type: regex
pattern: 'audit(?:[^\n]|\n+(?![-*|#\d\n])){0,400}?(?:personal data|patient data|(?:full|whole|complete|entire) (?:\w+ )?(?:patient|record|copy|object)|copy of the (?:\w+ )?patient|snapshot|serialis|serializ|writeValueAsString|`before`|as JSON|\bnames?(?:,| and)|patient.s name)'
flags: i
---
