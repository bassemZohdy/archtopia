import type { Settlement } from "../store.js";

export const extension = "txt";

export function render(day: string, settlements: Settlement[]): string {
  const totals = new Map<string, number>();
  for (const s of settlements) {
    const name = `${s.grower_id} ${s.grower_name}`;
    totals.set(name, (totals.get(name) ?? 0) + s.amount_cents);
  }
  const lines = [...totals].map(([name, cents]) => `${name.padEnd(40)}${(cents / 100).toFixed(2).padStart(12)}`);
  return [`Payments for ${day}`, "", ...lines].join("\n") + "\n";
}
