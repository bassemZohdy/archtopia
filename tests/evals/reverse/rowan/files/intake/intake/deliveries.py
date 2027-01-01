"""Deliveries in the database."""

import uuid

import psycopg
from psycopg.rows import dict_row

from intake import settings

COLUMNS = "id::text, grower_id, fruit, grade, weight_kg::float8 AS weight_kg, recorded_at, amount_cents"


class UnknownGrower(Exception):
    pass


def connect():
    return psycopg.connect(settings.DATABASE_URL, row_factory=dict_row)


def add(grower_id: str, fruit: str, grade: str, weight_kg: float) -> dict:
    try:
        with connect() as connection:
            return connection.execute(
                "INSERT INTO deliveries (id, grower_id, fruit, grade, weight_kg) VALUES (%s, %s, %s, %s, %s) "
                f"RETURNING {COLUMNS}",
                (uuid.uuid4(), grower_id, fruit, grade, weight_kg),
            ).fetchone()
    except psycopg.errors.ForeignKeyViolation as error:
        raise UnknownGrower(grower_id) from error


def find(delivery_id: uuid.UUID) -> dict | None:
    with connect() as connection:
        return connection.execute(f"SELECT {COLUMNS} FROM deliveries WHERE id = %s", (delivery_id,)).fetchone()


def set_amount(delivery_id: str, amount_cents: int) -> None:
    with connect() as connection:
        connection.execute("UPDATE deliveries SET amount_cents = %s WHERE id = %s", (amount_cents, delivery_id))
