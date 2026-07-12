from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    class_name: str
    stop: str