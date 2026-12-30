import { Router } from "express";
import { z } from "zod";
import { signedIn, type User } from "./auth";
import { db } from "./db";

export const invoices = Router();
invoices.use(signedIn);

invoices.get("/invoices/:id", async (req, res) => {
  const user: User = res.locals.user;
  const found = await db.query("SELECT * FROM invoices WHERE id = $1 AND clinic_id = $2", [
    req.params.id,
    user.clinicId,
  ]);
  if (found.rowCount === 0) return res.sendStatus(404);
  res.json(found.rows[0]);
});

const ExportRequest = z.object({ invoiceIds: z.array(z.string().uuid()).min(1).max(500) });

invoices.post("/exports", async (req, res) => {
  const user: User = res.locals.user;
  const { invoiceIds } = ExportRequest.parse(req.body);
  const job = await db.query(
    "INSERT INTO export_jobs (invoice_ids, requested_by, email) VALUES ($1, $2, $3) RETURNING id",
    [invoiceIds, user.id, user.email],
  );
  res.status(202).json({ job: job.rows[0].id });
});
