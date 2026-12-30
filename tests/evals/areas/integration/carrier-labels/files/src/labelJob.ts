import { createLabel } from "./carrierClient";
import { shipments } from "./shipments";
import { onMessage } from "./queue";

onMessage("print-label", async (message: { shipmentId: string }) => {
  const shipment = await shipments.get(message.shipmentId);
  const label = await createLabel(shipment);
  shipment.crr_ref = label.crr_ref;
  shipment.sts_cd = label.sts_cd;
  await shipments.save(shipment);
});
