from datetime import date

import store


def remind():
    late = store.rows(
        "SELECT name, lent_to, due FROM tools WHERE lent_to IS NOT NULL AND due < ?",
        date.today().isoformat(),
    )
    for tool in late:
        print(f"{tool['lent_to']}: please bring back {tool['name']}")
