function required(name: string): string {
  const value = process.env[name];
  if (!value) throw new Error(`${name} is not set`);
  return value;
}

export const settings = {
  databaseUrl: required("DATABASE_URL"),
  brokerUrl: required("BROKER_URL"),
  priceApiUrl: process.env.PRICE_API_URL ?? "https://prices.example.com",
  statementSchedule: process.env.STATEMENT_SCHEDULE ?? "30 2 * * *",
};
