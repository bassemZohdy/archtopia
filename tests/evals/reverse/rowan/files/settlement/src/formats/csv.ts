import type { Settlement } from "../store.js";

export const extension = "csv";

const quote = (value: string) => `"${value.replaceAll('"', '""')}"`;

export function render(day: string, settlements: Settlement[]): string {
  const rows = settlements.map((s) =>
    [day, quote(s.grower_id), quote(s.grower_name), s.delivery_id, (s.amount_cents / 100).toFixed(2)].join(","),
  );
  return ["day,grower_id,grower_name,delivery_id,amount", ...rows].join("\n") + "\n";
}
