from pydantic import BaseModel, Field


class BusCreate(BaseModel):
    bus_number: str
    registration_number: str
    capacity: int = Field(gt=0)
    status: str = "Active"