import { createServer } from "node:http";
import amqp from "amqplib";
import cron from "node-cron";
import { consume } from "./consumer.js";
import { settings } from "./settings.js";
import { writeStatement } from "./statements.js";

const connection = await amqp.connect(settings.brokerUrl);
connection.on("error", (error) => console.error("Broker connection failed", error));
connection.on("close", () => process.exit(1));
await consume(await connection.createChannel());

cron.schedule(settings.statementSchedule, async () => {
  const yesterday = new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString().slice(0, 10);
  await writeStatement(yesterday).catch((error) => console.error("No statement written", error));
});

createServer((request, response) => {
  response.writeHead(request.url === "/health" ? 200 : 404).end();
}).listen(8081);
