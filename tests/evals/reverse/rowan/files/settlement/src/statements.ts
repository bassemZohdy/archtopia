import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { settings } from "./settings.js";
import { settledOn, type Settlement } from "./store.js";

interface Format {
  extension: string;
  render(day: string, settlements: Settlement[]): string;
}

export async function writeStatement(day: string): Promise<void> {
  const format = (await import(`./formats/${settings.statementFormat}.js`)) as Format;
  const settlements = await settledOn(day);
  await mkdir(settings.statementDir, { recursive: true });
  await writeFile(join(settings.statementDir, `${day}.${format.extension}`), format.render(day, settlements));
  console.log(`Statement for ${day}: ${settlements.length} deliveries`);
}
