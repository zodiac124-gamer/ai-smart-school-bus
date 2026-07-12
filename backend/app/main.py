from fastapi import FastAPI

from app.database.db import engine
from app.models.student import Student
from app.api.student_api import router as student_router

Student.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Smart School Bus System",
    version="1.0.0"
)

app.include_router(student_router)


@app.get("/")
def home():
    return {
        "message": "Backend Connected Successfully!",
        "database": "PostgreSQL Connected"
    }