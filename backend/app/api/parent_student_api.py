from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.parent_student import ParentStudentCreate

from app.services.parent_student_service import (
    link_parent_student,
    get_all_links,
    get_students_by_parent,
    get_parents_by_student,
    delete_link
)

router = APIRouter(tags=["Parent-Student Management"])


@router.post("/parent-students")
def create_link(
    data: ParentStudentCreate,
    db: Session = Depends(get_db)
):
    try:
        return link_parent_student(db, data)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Relationship already exists or referenced record is invalid"
        )


@router.get("/parent-students")
def get_links(db: Session = Depends(get_db)):
    return get_all_links(db)


@router.get("/parents/{parent_id}/students")
def get_parent_students(
    parent_id: int,
    db: Session = Depends(get_db)
):
    return get_students_by_parent(db, parent_id)


@router.get("/students/{student_id}/parents")
def get_student_parents(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_parents_by_student(db, student_id)


@router.delete("/parent-students/{link_id}")
def remove_link(
    link_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_link(db, link_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Relationship not found"
        )

    return {
        "message": "Relationship deleted successfully"
    }