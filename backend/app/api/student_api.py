from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.student import StudentCreate
from app.services.student_service import create_student, get_all_students

router = APIRouter()


@router.post("/students")
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    return create_student(db, student)


@router.get("/students")
def get_students(db: Session = Depends(get_db)):
    return get_all_students(db)