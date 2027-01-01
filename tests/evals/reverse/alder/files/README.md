# Orchard

Growers bring fruit to the co-operative. A clerk weighs it, and the grower is paid the market price of the day.

- `intake/` records deliveries.
- `settlement/` works out what each delivery is worth.
- Growers look up their deliveries and payments in the portal.

## Run it

You need Docker with Compose.

```sh
cp env.example .env    # then fill in the passwords
docker compose up --build
```

Record a delivery. The grower has to be in the `growers` table.

```sh
curl -X POST localhost:8080/deliveries -H 'content-type: application/json' \
  -d '{"grower_id": "G-104", "fruit": "apple", "grade": "A", "weight_kg": 412.5}'
```
