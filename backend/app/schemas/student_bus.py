from pydantic import BaseModel, Field


class StudentBusCreate(BaseModel):
    student_id: int = Field(gt=0)

    bus_id: int = Field(gt=0)

    stop_id: int = Field(gt=0)