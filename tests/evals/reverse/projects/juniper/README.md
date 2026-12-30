# Orchard

Growers bring fruit to the co-operative. A clerk weighs it, and later the grower is paid for it.

We want to record deliveries in one service and work out the payment in another one, so that a problem with payments
never stops the weighbridge. The first service tells the second one about each delivery, see
[messages/delivery-recorded.json](messages/delivery-recorded.json).

```sh
pip install -e .
uvicorn intake.main:app --reload
```
