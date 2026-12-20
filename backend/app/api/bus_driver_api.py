from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.bus_driver import BusDriverCreate

from app.services.bus_driver_service import (
    assign_driver,
    get_all_assignments,
    get_driver_by_bus,
    get_bus_by_driver,
    delete_assignment
)

router = APIRouter(tags=["Bus-Driver Management"])


@router.post("/bus-drivers")
def create_assignment(
    data: BusDriverCreate,
    db: Session = Depends(get_db)
):
    try:
        return assign_driver(db, data)

    except ValueError as error:
        message = str(error)

        if message in ("Bus not found", "Driver not found"):
            raise HTTPException(
                status_code=404,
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
            detail="Bus or driver is already assigned, or assignment is invalid"
        )


@router.get("/bus-drivers")
def get_assignments(db: Session = Depends(get_db)):
    return get_all_assignments(db)


@router.get("/buses/{bus_id}/driver")
def get_assigned_driver(
    bus_id: int,
    db: Session = Depends(get_db)
):
    driver = get_driver_by_bus(db, bus_id)

    if driver is None:
        raise HTTPException(
            status_code=404,
            detail="No driver assigned to this bus"
        )

    return driver


@router.get("/drivers/{driver_id}/bus")
def get_assigned_bus(
    driver_id: int,
    db: Session = Depends(get_db)
):
    bus = get_bus_by_driver(db, driver_id)

    if bus is None:
        raise HTTPException(
            status_code=404,
            detail="No bus assigned to this driver"
        )

    return bus


@router.delete("/bus-drivers/{assignment_id}")
def remove_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_assignment(db, assignment_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Assignment not found"
        )

    return {
        "message": "Assignment deleted successfully"
    }