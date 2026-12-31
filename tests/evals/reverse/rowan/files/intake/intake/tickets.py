"""The paper ticket that the grower takes home."""

import logging
import subprocess

from intake import settings

log = logging.getLogger("uvicorn.error")


def print_ticket(delivery: dict) -> None:
    if not settings.TICKET_PRINTER:
        return
    text = (
        f"Delivery {delivery['id']}\n"
        f"Grower   {delivery['grower_id']}\n"
        f"Fruit    {delivery['fruit']}, grade {delivery['grade']}\n"
        f"Weight   {delivery['weight_kg']} kg\n"
    )
    try:
        subprocess.run(["lp", "-d", settings.TICKET_PRINTER], input=text, text=True, check=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        log.exception("No ticket for delivery %s", delivery["id"])
