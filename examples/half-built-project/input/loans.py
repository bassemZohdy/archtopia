from datetime import date, timedelta

import store

DAYS = 14


def lend(tool_id, member):
    tool = store.rows("SELECT lent_to FROM tools WHERE id = ?", tool_id)
    if not tool or tool[0]["lent_to"]:
        return False
    due = date.today() + timedelta(days=DAYS)
    store.write("UPDATE tools SET lent_to = ?, due = ? WHERE id = ?", member, due.isoformat(), tool_id)
    return True


def give_back(tool_id):
    tool = store.rows("SELECT due FROM tools WHERE id = ?", tool_id)[0]
    to_pay = 0
    if tool["due"] and tool["due"] < date.today().isoformat():
        from fines import fine_for

        to_pay = fine_for(tool["due"])
    store.write("UPDATE tools SET lent_to = NULL, due = NULL WHERE id = ?", tool_id)
    return to_pay


def extend(tool_id, days):
    raise NotImplementedError("ask the group how often")
