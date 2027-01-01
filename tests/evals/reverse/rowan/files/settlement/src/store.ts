import pg from "pg";
import { settings } from "./settings.js";

export interface Settlement {
  delivery_id: string;
  grower_id: string;
  grower_name: string;
  amount_cents: number;
}

const pool = new pg.Pool({ connectionString: settings.databaseUrl });
pool.on("error", (error) => console.error("Database connection lost", error));

export async function bonusOf(growerId: string): Promise<number> {
  const result = await pool.query("SELECT bonus_percent::float8 AS bonus FROM growers WHERE id = $1", [growerId]);
  return result.rows[0].bonus;
}

export async function save(deliveryId: string, centsPerKg: number, amountCents: number): Promise<void> {
  await pool.query(
    `INSERT INTO settlements (delivery_id, price_cents_per_kg, amount_cents) VALUES ($1, $2, $3)
     ON CONFLICT (delivery_id) DO NOTHING`,
    [deliveryId, centsPerKg, amountCents],
  );
}

export async function settledOn(day: string): Promise<Settlement[]> {
  const result = await pool.query<Settlement>(
    `SELECT s.delivery_id, g.id AS grower_id, g.name AS grower_name, s.amount_cents
     FROM settlements s JOIN deliveries d ON d.id = s.delivery_id JOIN growers g ON g.id = d.grower_id
     WHERE (s.settled_at AT TIME ZONE 'UTC')::date = $1::date
     ORDER BY g.id, s.settled_at`,
    [day],
  );
  return result.rows;
}
