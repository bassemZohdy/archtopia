export interface Delivery {
  order: string;
  deliveryDate?: string;
}

export async function getDelivery(order: string): Promise<Delivery> {
  const response = await fetch(`http://shipping.internal/shipments/${order}`);
  if (!response.ok) throw new Error(`Shipping answered ${response.status}`);
  return (await response.json()) as Delivery;
}
