from fastapi import FastAPI, HTTPException

import loans
import store

app = FastAPI()
store.create_tables()


@app.get("/tools")
def tools():
    return store.rows("SELECT id, name, lent_to FROM tools ORDER BY name")


@app.post("/tools/{tool_id}/lend")
def lend(tool_id: int, member: str):
    if not loans.lend(tool_id, member):
        raise HTTPException(409, "This tool is not on the shelf")
    return {"tool": tool_id, "member": member}


@app.post("/tools/{tool_id}/return")
def give_back(tool_id: int):
    return {"tool": tool_id, "to_pay": loans.give_back(tool_id)}


@app.post("/tools/{tool_id}/extend")
def extend(tool_id: int, days: int):
    return loans.extend(tool_id, days)
