from datetime import datetime
from ninja import Schema
from pydantic import Field


class EventIn(Schema):
    title: str = Field(min_length=1, max_length=200)
    city: str = Field(min_length=1, max_length=100)
    starts_at: datetime
    capacity: int = Field(ge=0)


class EventOut(EventIn):
    id: int