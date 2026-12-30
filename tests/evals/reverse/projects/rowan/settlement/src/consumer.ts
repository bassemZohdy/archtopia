import type { Channel } from "amqplib";
import { payout } from "./payout.js";
import { priceFor } from "./prices.js";
import { bonusOf, save } from "./store.js";

interface Delivery {
  id: string;
  grower_id: string;
  fruit: string;
  grade: string;
  weight_kg: number;
  recorded_at: string;
}

const EXCHANGE = "orchard";
const QUEUE = "settlement.recorded";
const FAILED = "settlement.failed";

async function settle(delivery: Delivery): Promise<number> {
  const centsPerKg = await priceFor(delivery.fruit, delivery.recorded_at.slice(0, 10));
  const bonusPercent = await bonusOf(delivery.grower_id);
  const amountCents = payout(delivery.weight_kg, delivery.grade, centsPerKg, bonusPercent);
  await save(delivery.id, centsPerKg, amountCents);
  return amountCents;
}

export async function consume(channel: Channel): Promise<void> {
  await channel.assertExchange(EXCHANGE, "topic", { durable: true });
  await channel.assertQueue(FAILED, { durable: true });
  await channel.assertQueue(QUEUE, { durable: true, deadLetterExchange: "", deadLetterRoutingKey: FAILED });
  await channel.bindQueue(QUEUE, EXCHANGE, "delivery.recorded");
  await channel.prefetch(1);
  await channel.consume(QUEUE, async (message) => {
    if (!message) return;
    try {
      const delivery = JSON.parse(message.content.toString()) as Delivery;
      const amountCents = await settle(delivery);
      const settled = { delivery_id: delivery.id, amount_cents: amountCents };
      channel.publish(EXCHANGE, "delivery.settled", Buffer.from(JSON.stringify(settled)), { persistent: true });
      channel.ack(message);
    } catch (error) {
      console.error("Cannot settle a delivery", error);
      channel.nack(message, false, false);
    }
  });
}
