import { expect, test, vi } from "vitest";
import { getDelivery } from "../src/shipping";

test("reads the delivery date", async () => {
  const answer = { order: "A-17", deliveryDate: "2026-10-02" };
  vi.stubGlobal("fetch", async () => new Response(JSON.stringify(answer)));

  expect((await getDelivery("A-17")).deliveryDate).toBe("2026-10-02");
});
