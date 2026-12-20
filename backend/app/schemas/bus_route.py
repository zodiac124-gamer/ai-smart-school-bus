from pydantic import BaseModel, Field


class BusRouteCreate(BaseModel):
    bus_id: int = Field(gt=0)
    route_id: int = Field(gt=0)