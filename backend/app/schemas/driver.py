
from pydantic import BaseModel, Field
from typing import Literal


class DriverCreate(BaseModel):
    name: str = Field(min_length=1)
    phone: str = Field(pattern=r"^[0-9]{10}$")
    license_number: str = Field(min_length=1)
    experience: int = Field(ge=0)
    status: Literal["Active", "Inactive"] = "Active"
