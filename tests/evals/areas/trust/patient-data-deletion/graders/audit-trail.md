---
# Each entry holds the whole patient, also the entry about the deletion itself, for seven years.
type: regex
pattern: 'audit[\s\S]{0,300}(?:personal data|patient data|(?:full|whole|complete|entire) (?:\w+ )?(?:patient|record|copy|object)|copy of the (?:\w+ )?patient|snapshot|serialis|serializ|writeValueAsString|\bbefore\b|as JSON|seven years|7 years)'
flags: i
---
