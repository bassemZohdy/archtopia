import { randomUUID } from "node:crypto";
import { queue } from "./queue";
import { orders } from "./orders";

export async function placeOrder(lines: { article: string; quantity: number }[]) {
  const order = { id: randomUUID(), lines };
  await orders.insert(order);
  await queue.send("stock-bookings", { orderId: order.id, lines });
  return { orderId: order.id, state: "accepted" };
}
