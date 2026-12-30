"""Reads orders from the queue and asks the warehouse to ship them."""

import os
import urllib.request

import pika


def ship(channel, method, properties, body):
    request = urllib.request.Request(os.environ["WAREHOUSE_URL"] + "/shipments", data=body, method="POST")
    urllib.request.urlopen(request, timeout=10)
    channel.basic_ack(method.delivery_tag)


if __name__ == "__main__":
    channel = pika.BlockingConnection(pika.URLParameters(os.environ["QUEUE_URL"])).channel()
    channel.queue_declare("orders")
    channel.basic_consume("orders", ship)
    channel.start_consuming()
