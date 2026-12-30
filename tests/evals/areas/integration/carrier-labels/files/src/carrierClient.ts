import type { Shipment } from "./shipments";

export interface LabelAnswer {
  crr_ref: string;
  sts_cd: "01" | "07" | "99";
  pdf_b64: string;
}

export async function createLabel(shipment: Shipment): Promise<LabelAnswer> {
  for (let attempt = 1; ; attempt++) {
    const response = await fetch("http://gateway.internal/carrier/labels", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ svc_tp: shipment.svc_tp, rcv: shipment.address, wgt_g: shipment.weight }),
    });
    if (response.ok) return (await response.json()) as LabelAnswer;
    if (attempt === 3) throw new Error(`No label for ${shipment.id}: ${response.status}`);
  }
}
