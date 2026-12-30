import os

DATABASE_URL = os.environ["DATABASE_URL"]
BROKER_URL = os.environ["BROKER_URL"]
TICKET_PRINTER = os.environ.get("TICKET_PRINTER", "")
