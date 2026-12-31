import uuid
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from intake import deliveries, events

app = FastAPI(title="Intake")


class NewDelivery(BaseModel):
    grower_id: str
    fruit: Literal["apple", "pear", "plum"]
    grade: Literal["A", "B", "C"]
    weight_kg: float = Field(gt=0, le=40000)


@app.post("/deliveries", status_code=201)
def record_delivery(new: NewDelivery) -> dict:
    try:
        delivery = deliveries.add(new.grower_id, new.fruit, new.grade, new.weight_kg)
    except deliveries.UnknownGrower:
        raise HTTPException(422, "This grower is not known")
    events.publish_recorded(delivery)
    return delivery


@app.get("/deliveries/{delivery_id}")
def show_delivery(delivery_id: uuid.UUID) -> dict:
    delivery = deliveries.find(delivery_id)
    if delivery is None:
        raise HTTPException(404, "No such delivery")
    return delivery
