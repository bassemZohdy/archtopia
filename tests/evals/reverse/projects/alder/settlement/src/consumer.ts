import type { Channel } from "amqplib";
import { announceSettled } from "./announce.js";
import { payout } from "./payout.js";
import { priceFor } from "./prices.js";
import { save } from "./store.js";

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

export async function consume(channel: Channel): Promise<void> {
  await channel.assertExchange(EXCHANGE, "topic", { durable: true });
  await channel.assertQueue(QUEUE, { durable: true });
  await channel.bindQueue(QUEUE, EXCHANGE, "delivery.recorded");
  await channel.prefetch(1);
  await channel.consume(QUEUE, async (message) => {
    if (!message) return;
    try {
      const delivery = JSON.parse(message.content.toString()) as Delivery;
      const centsPerKg = await priceFor(delivery.fruit, delivery.recorded_at.slice(0, 10));
      const amountCents = payout(delivery.weight_kg, delivery.grade, centsPerKg);
      await save(delivery.id, centsPerKg, amountCents);
      await announceSettled(channel, delivery.id, amountCents);
      channel.ack(message);
    } catch (error) {
      console.error("Cannot settle a delivery", error);
      channel.nack(message, false, false);
    }
  });
}
