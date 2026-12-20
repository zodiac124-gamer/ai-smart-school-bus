from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.student_bus import StudentBusCreate
from app.services.student_bus_service import (
    assign_student,
    get_all_assignments,
    get_assignment_by_student,
    get_students_by_bus,
    get_students_by_stop,
    delete_assignment
)


router = APIRouter(tags=["Student-Bus Management"])


@router.post("/student-buses")
def create_assignment(
    data: StudentBusCreate,
    db: Session = Depends(get_db)
):
    try:
        return assign_student(db, data)

    except ValueError as error:
        db.rollback()
        message = str(error)

        if message in (
            "Student not found",
            "Bus not found",
            "Route stop not found",
            "Route not found"
        ):
            raise HTTPException(
                status_code=404,
                detail=message
            )

        if message in (
            "Student already has a bus assignment",
            "Bus capacity is full"
        ):
            raise HTTPException(
                status_code=409,
                detail=message
            )

        raise HTTPException(
            status_code=400,
            detail=message
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Student already assigned or invalid assignment"
        )


@router.get("/student-buses")
def get_assignments(db: Session = Depends(get_db)):
    return get_all_assignments(db)


@router.get("/students/{student_id}/bus")
def get_student_assignment(
    student_id: int,
    db: Session = Depends(get_db)
):
    assignment = get_assignment_by_student(db, student_id)

    if assignment is None:
        raise HTTPException(
            status_code=404,
            detail="Student has no bus assignment"
        )

    return assignment


@router.get("/buses/{bus_id}/students")
def get_bus_students(
    bus_id: int,
    db: Session = Depends(get_db)
):
    return get_students_by_bus(db, bus_id)


@router.get("/route-stops/{stop_id}/students")
def get_stop_students(
    stop_id: int,
    db: Session = Depends(get_db)
):
    return get_students_by_stop(db, stop_id)


@router.delete("/student-buses/{assignment_id}")
def remove_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    try:
        deleted = delete_assignment(db, assignment_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Assignment not found"
            )

        return {
            "message": "Assignment deleted successfully"
        }

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Assignment is linked to another record"
        )