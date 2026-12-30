import json

import redis

from printshop.pdf import make_print_file

store = redis.Redis(host="store", decode_responses=True)


def main() -> None:
    while True:
        _, message = store.brpop("to-print")
        order_id = json.loads(message)["order"]
        order = store.hgetall(f"order:{order_id}")
        make_print_file(order["pdf"], order["paper"], f"/data/out/{order_id}.pdf")
        store.hset(f"order:{order_id}", "state", "ready")


if __name__ == "__main__":
    main()
