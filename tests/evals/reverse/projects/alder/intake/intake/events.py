"""Messages to the broker."""

import json

import pika

from intake import settings

EXCHANGE = "orchard"


def publish_recorded(delivery: dict) -> None:
    connection = pika.BlockingConnection(pika.URLParameters(settings.BROKER_URL))
    try:
        channel = connection.channel()
        channel.exchange_declare(EXCHANGE, exchange_type="topic", durable=True)
        channel.confirm_delivery()
        channel.basic_publish(
            EXCHANGE,
            "delivery.recorded",
            json.dumps(delivery, default=str).encode(),
            pika.BasicProperties(content_type="application/json", delivery_mode=2),
        )
    finally:
        connection.close()
