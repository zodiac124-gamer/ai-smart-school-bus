
from pydantic import BaseModel, Field
from typing import Literal


class RouteCreate(BaseModel):
    route_name: str = Field(min_length=1)
    start_location: str = Field(min_length=1)
    end_location: str = Field(min_length=1)
    distance_km: float = Field(gt=0)
    estimated_duration: int = Field(gt=0)
    status: Literal["Active", "Inactive"] = "Active"
