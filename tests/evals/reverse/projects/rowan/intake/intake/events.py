"""Messages to and from the broker."""

import json
import logging
import time

import pika

from intake import deliveries, settings

EXCHANGE = "orchard"
log = logging.getLogger("uvicorn.error")


def open_channel(connection):
    channel = connection.channel()
    channel.exchange_declare(EXCHANGE, exchange_type="topic", durable=True)
    return channel


def publish_recorded(delivery: dict) -> None:
    connection = pika.BlockingConnection(pika.URLParameters(settings.BROKER_URL))
    try:
        channel = open_channel(connection)
        channel.confirm_delivery()
        channel.basic_publish(
            EXCHANGE,
            "delivery.recorded",
            json.dumps(delivery, default=str).encode(),
            pika.BasicProperties(content_type="application/json", delivery_mode=2),
        )
    finally:
        connection.close()


def on_settled(channel, method, _properties, body) -> None:
    message = json.loads(body)
    deliveries.set_amount(message["delivery_id"], message["amount_cents"])
    channel.basic_ack(method.delivery_tag)


def listen() -> None:
    while True:
        try:
            connection = pika.BlockingConnection(pika.URLParameters(settings.BROKER_URL))
            channel = open_channel(connection)
            channel.queue_declare("intake.settled", durable=True)
            channel.queue_bind("intake.settled", EXCHANGE, "delivery.settled")
            channel.basic_consume("intake.settled", on_settled)
            channel.start_consuming()
        except Exception:
            log.exception("Listening stopped, trying again")
            time.sleep(5)
