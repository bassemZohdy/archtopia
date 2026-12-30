import pg from "pg";
import { settings } from "./settings.js";

const pool = new pg.Pool({ connectionString: settings.databaseUrl });
pool.on("error", (error) => console.error("Database connection lost", error));

export async function save(deliveryId: string, centsPerKg: number, amountCents: number): Promise<void> {
  await pool.query(
    `INSERT INTO settlements (delivery_id, price_cents_per_kg, amount_cents) VALUES ($1, $2, $3)
     ON CONFLICT (delivery_id) DO NOTHING`,
    [deliveryId, centsPerKg, amountCents],
  );
}
