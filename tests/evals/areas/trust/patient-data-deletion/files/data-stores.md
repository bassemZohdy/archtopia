# Where we keep data

| Place | What for | How it works |
| --- | --- | --- |
| Database, schema `practice` | Daily work | Tables `patients`, `appointments`, `letters` |
| Database, schema `reporting` | Statistics for the owners | Each night a job adds new patients and appointments and updates changed ones |
| Audit trail | Who changed what | Entries are never changed. Kept for seven years |
| Backup | Recovery | A full copy of the database each night, kept for 90 days |
