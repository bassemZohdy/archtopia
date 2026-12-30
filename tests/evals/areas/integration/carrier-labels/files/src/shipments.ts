export interface Shipment {
  id: string;
  address: string;
  weight: number;
  svc_tp: "X1" | "X4";
  crr_ref?: string;
  sts_cd?: "01" | "07" | "99";
}

export function isReadyForPickup(shipment: Shipment): boolean {
  return shipment.sts_cd === "07" && shipment.svc_tp !== "X4";
}

export { shipments } from "./database";
