# Invoicing

Clinics send invoices to their patients with this service. One installation serves all clinics.

- `src/auth.ts` checks who calls. The identity service of our group signs the tokens. Six more applications of the group use the same identity service and the same key.
- `src/invoices.ts` holds the HTTP routes.
- `src/exportWorker.ts` runs in the background. It takes export jobs from the table `export_jobs`, writes a CSV file and mails a link that works for one hour.
