import { Router } from "express";
import { newCheckout, oldCheckout } from "./checkouts";
import { useNewCheckout } from "./newCheckout";

export const checkout = Router();

checkout.all("/checkout/:step", async (req, res) => {
  const version = (await useNewCheckout()) ? newCheckout : oldCheckout;
  await version.handle(req.params.step, req, res);
});
