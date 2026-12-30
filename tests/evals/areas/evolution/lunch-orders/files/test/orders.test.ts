import { expect, test } from "vitest";
import { EventBus } from "../src/eventBus";
import { Orders } from "../src/orders";

test("refuses an order after half past ten", () => {
  const clock = { now: () => new Date(2026, 9, 5, 10, 31) };
  const orders = new Orders({ add: () => {} }, new EventBus(), clock);

  expect(() => orders.place("desk 12", "soup")).toThrow("Too late for today");
});
