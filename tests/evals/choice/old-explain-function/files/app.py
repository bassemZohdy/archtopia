"""Takes orders over HTTP and puts them on the queue."""

import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

import pika

DATABASE = os.environ.get("ORDERS_DB", "orders.db")


class Orders(BaseHTTPRequestHandler):
    def do_POST(self):
        order = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        with sqlite3.connect(DATABASE) as database:
            database.execute("CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, body TEXT)")
            database.execute("INSERT INTO orders VALUES (?, ?)", (order["id"], json.dumps(order)))
        connection = pika.BlockingConnection(pika.URLParameters(os.environ["QUEUE_URL"]))
        connection.channel().basic_publish("", "orders", json.dumps(order).encode())
        connection.close()
        self.send_response(202)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("", 8080), Orders).serve_forever()
