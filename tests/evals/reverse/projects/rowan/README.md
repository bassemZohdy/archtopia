# Orchard

Growers bring fruit to the co-operative. A clerk weighs it, and the grower is paid the market price of the day.

- `intake/` records deliveries and prints a ticket for the grower.
- `settlement/` works out what each delivery is worth and writes a statement file every night. Accounts pays from it.
- `db/` holds the database schema.

The thinking behind it is in [docs/design.md](docs/design.md).

## Run it

You need Docker with Compose.

```sh
cp env.example .env    # then fill in the passwords and the key of the price service
docker compose up --build
```

Record a delivery. The grower has to be in the `growers` table.

```sh
curl -X POST localhost:8080/deliveries -H 'content-type: application/json' \
  -d '{"grower_id": "G-104", "fruit": "apple", "grade": "A", "weight_kg": 412.5}'
```

`GET /deliveries/<id>` shows the delivery, and the amount once it is settled.

Leave `TICKET_PRINTER` empty to work without a printer.
