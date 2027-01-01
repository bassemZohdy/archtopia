"""The paper ticket that the grower takes home."""

import os
import subprocess


def print_ticket(delivery: dict) -> None:
    text = (
        f"Delivery {delivery['id']}\n"
        f"Grower   {delivery['grower_id']}\n"
        f"Fruit    {delivery['fruit']}, grade {delivery['grade']}\n"
        f"Weight   {delivery['weight_kg']} kg\n"
    )
    subprocess.run(["lp", "-d", os.environ["TICKET_PRINTER"]], input=text, text=True, check=True, timeout=10)
