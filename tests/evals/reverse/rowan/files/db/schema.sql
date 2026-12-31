CREATE TABLE growers (
    id            text PRIMARY KEY,
    name          text NOT NULL,
    bonus_percent numeric(4, 1) NOT NULL DEFAULT 0
);

CREATE TABLE deliveries (
    id           uuid PRIMARY KEY,
    grower_id    text NOT NULL REFERENCES growers (id),
    fruit        text NOT NULL CHECK (fruit IN ('apple', 'pear', 'plum')),
    grade        text NOT NULL CHECK (grade IN ('A', 'B', 'C')),
    weight_kg    numeric(8, 1) NOT NULL CHECK (weight_kg > 0),
    recorded_at  timestamptz NOT NULL DEFAULT now(),
    amount_cents integer
);

CREATE TABLE settlements (
    delivery_id        uuid PRIMARY KEY REFERENCES deliveries (id),
    price_cents_per_kg integer NOT NULL,
    amount_cents       integer NOT NULL,
    settled_at         timestamptz NOT NULL DEFAULT now()
);
