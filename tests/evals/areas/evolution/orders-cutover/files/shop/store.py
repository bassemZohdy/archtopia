import logging

import psycopg

from shop.connections import new_database, old_database

INSERT = "INSERT INTO orders (id, customer, total, placed_at) VALUES (%s, %s, %s, %s)"

log = logging.getLogger(__name__)


def save(order) -> None:
    values = (order.id, order.customer, order.total, order.placed_at)
    with old_database() as connection:
        connection.execute(INSERT, values)
    try:
        with new_database() as connection:
            connection.execute(INSERT, values)
    except psycopg.Error:
        log.info("order %s is not in the new database", order.id)
