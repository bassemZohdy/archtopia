import sys
from datetime import date, timedelta
from itertools import batched

from connections import mail, shop, warehouse


def load(day: date) -> None:
    rows = shop.execute(
        "SELECT place, sold_at, article, amount FROM sales WHERE sold_at >= %s AND sold_at < %s",
        (day, day + timedelta(days=1)),
    )
    for batch in batched(rows, 5000):
        warehouse.cursor().executemany(
            "INSERT INTO sales_facts (place, sold_at, article, amount) VALUES (%s, %s, %s, %s)", batch)
        warehouse.commit()
    mail("Sales load", f"Sales of {day} are loaded.")


if __name__ == "__main__":
    load(date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today() - timedelta(days=1))
