import threading
import uuid
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import BackgroundTasks, FastAPI, HTTPException
from pydantic import BaseModel, Field

from intake import deliveries, events, tickets


@asynccontextmanager
async def lifespan(_app: FastAPI):
    threading.Thread(target=events.listen, daemon=True).start()
    yield


app = FastAPI(title="Intake", lifespan=lifespan)


class NewDelivery(BaseModel):
    grower_id: str
    fruit: Literal["apple", "pear", "plum"]
    grade: Literal["A", "B", "C"]
    weight_kg: float = Field(gt=0, le=40000)


@app.post("/deliveries", status_code=201)
def record_delivery(new: NewDelivery, background: BackgroundTasks) -> dict:
    try:
        delivery = deliveries.add(new.grower_id, new.fruit, new.grade, new.weight_kg)
    except deliveries.UnknownGrower:
        raise HTTPException(422, "This grower is not known")
    events.publish_recorded(delivery)
    background.add_task(tickets.print_ticket, delivery)
    return delivery


@app.get("/deliveries/{delivery_id}")
def show_delivery(delivery_id: uuid.UUID) -> dict:
    delivery = deliveries.find(delivery_id)
    if delivery is None:
        raise HTTPException(404, "No such delivery")
    return delivery
