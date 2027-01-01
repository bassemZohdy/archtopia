import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { settings } from "./settings.js";

/** The market price for one kilogram, in cents. A price does not change during the day, so it is kept on disk. */
export async function priceFor(fruit: string, day: string): Promise<number> {
  const file = join(settings.priceCacheDir, `${day}-${fruit}.json`);
  const known = await readFile(file, "utf8").catch(() => undefined);
  if (known) return (JSON.parse(known) as { cents_per_kg: number }).cents_per_kg;

  const url = new URL("/v1/daily", settings.priceApiUrl);
  url.searchParams.set("fruit", fruit);
  url.searchParams.set("day", day);
  const response = await fetch(url, {
    headers: { authorization: `Bearer ${settings.priceApiKey}` },
    signal: AbortSignal.timeout(5000),
  });
  if (!response.ok) throw new Error(`No price for ${fruit} on ${day}: HTTP ${response.status}`);

  const price = (await response.json()) as { cents_per_kg: number };
  await mkdir(settings.priceCacheDir, { recursive: true });
  await writeFile(file, JSON.stringify(price));
  return price.cents_per_kg;
}
