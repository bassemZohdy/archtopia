function required(name: string): string {
  const value = process.env[name];
  if (!value) throw new Error(`${name} is not set`);
  return value;
}

export const settings = {
  databaseUrl: required("DATABASE_URL"),
  brokerUrl: required("BROKER_URL"),
  priceApiUrl: required("PRICE_API_URL"),
  priceApiKey: required("PRICE_API_KEY"),
  priceCacheDir: process.env.PRICE_CACHE_DIR ?? "/var/cache/prices",
  statementDir: process.env.STATEMENT_DIR ?? "/var/lib/statements",
  statementFormat: process.env.STATEMENT_FORMAT ?? "csv",
  statementSchedule: process.env.STATEMENT_SCHEDULE ?? "30 2 * * *",
};
