import { db } from "./db";
import { sendLink } from "./mail";
import { toCsv } from "./csv";
import { files } from "./files";

export async function runExport(job: { id: string; invoice_ids: string[]; email: string }) {
  const found = await db.query(
    "SELECT number, patient_name, treatment, amount FROM invoices WHERE id = ANY($1)",
    [job.invoice_ids],
  );
  const path = `exports/${job.id}.csv`;
  await files.write(path, toCsv(found.rows));
  await sendLink(job.email, await files.signedUrl(path, { minutes: 60 }));
  await db.query("UPDATE export_jobs SET done_at = now() WHERE id = $1", [job.id]);
}
