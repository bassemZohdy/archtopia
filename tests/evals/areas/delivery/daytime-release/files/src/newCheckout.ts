import { settings } from "./settings";

export async function useNewCheckout(): Promise<boolean> {
  try {
    const share = await settings.number("new-checkout-share");
    return Math.random() * 100 < share;
  } catch {
    return true;
  }
}
