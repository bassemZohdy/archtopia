"""Sends one order from the command line."""

import argparse
import json
import urllib.request


def parse_args(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("--url", default="http://localhost:8080")
    parser.add_argument("--item", action="append", default=[])
    return parser.parse_args(arguments)


if __name__ == "__main__":
    options = parse_args()
    order = json.dumps({"id": options.id, "items": options.item}).encode()
    urllib.request.urlopen(urllib.request.Request(options.url, data=order, method="POST"), timeout=10)
