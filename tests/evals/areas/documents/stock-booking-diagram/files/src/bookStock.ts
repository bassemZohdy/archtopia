import { orders } from "./orders";
import { queue } from "./queue";

queue.receive("stock-bookings", async (message: { orderId: string; lines: unknown[] }) => {
  const response = await fetch("http://stock.internal/bookings", {
    method: "PUT",
    headers: { "idempotency-key": message.orderId, "content-type": "application/json" },
    body: JSON.stringify(message.lines),
    signal: AbortSignal.timeout(3000),
  });
  if (response.status === 409) {
    await orders.setState(message.orderId, "sold out");
    return;
  }
  if (!response.ok) throw new Error(`Stock answered ${response.status}`);
  await orders.setState(message.orderId, "booked");
});
