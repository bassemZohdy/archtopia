import json
import uuid

import redis
from fastapi import FastAPI

app = FastAPI()
store = redis.Redis(host="store", decode_responses=True)


@app.post("/orders", status_code=202)
def place(pdf_url: str, paper: str):
    order_id = str(uuid.uuid4())
    store.hset(f"order:{order_id}", mapping={"pdf": pdf_url, "paper": paper, "state": "new"})
    store.lpush("to-print", json.dumps({"order": order_id}))
    return {"order": order_id}


@app.get("/orders/{order_id}")
def show(order_id: str):
    return store.hgetall(f"order:{order_id}")
