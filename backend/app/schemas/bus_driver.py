from pydantic import BaseModel, Field


class BusDriverCreate(BaseModel):
    bus_id: int = Field(gt=0)
    driver_id: int = Field(gt=0)