
from pydantic import BaseModel, Field
from typing import Literal


class ParentCreate(BaseModel):
    name: str = Field(min_length=1)
    phone: str = Field(pattern=r"^[0-9]{10}$")
    email: str = Field(
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )
    address: str = Field(min_length=1)
    status: Literal["Active", "Inactive"] = "Active"
