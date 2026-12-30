import json

import httpx

from assistant.settings import PAYMENTS_URL, SHOP_URL

DESCRIPTIONS = json.load(open("assistant/tools.json", encoding="utf-8"))


def order(order_id: str) -> str:
    return httpx.get(f"{SHOP_URL}/orders/{order_id}", timeout=5).text


def refund(order_id: str, amount: float) -> str:
    for _ in range(3):
        try:
            sent = httpx.post(f"{PAYMENTS_URL}/refunds", json={"order": order_id, "amount": amount}, timeout=5)
            sent.raise_for_status()
            return "paid back"
        except httpx.TimeoutException:
            continue
    return "not paid back"


def run(name: str, arguments: dict) -> str:
    return {"order": order, "refund": refund}[name](**arguments)
