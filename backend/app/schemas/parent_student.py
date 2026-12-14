from pydantic import BaseModel, Field


class ParentStudentCreate(BaseModel):
    parent_id: int = Field(gt=0)
    student_id: int = Field(gt=0)