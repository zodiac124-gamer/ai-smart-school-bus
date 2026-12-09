
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.bus import BusCreate
from app.services.bus_service import (
    create_bus,
    get_all_buses,
    get_bus_by_id,
    update_bus,
    delete_bus,
)

router = APIRouter(tags=["Bus Management"])


@router.post("/buses")
def add_bus(bus: BusCreate, db: Session = Depends(get_db)):
    try:
        return create_bus(db, bus)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Bus number or registration number already exists"
        )


@router.get("/buses")
def get_buses(db: Session = Depends(get_db)):
    return get_all_buses(db)


@router.get("/buses/{bus_id}")
def get_bus(bus_id: int, db: Session = Depends(get_db)):
    bus = get_bus_by_id(db, bus_id)

    if bus is None:
        raise HTTPException(
            status_code=404,
            detail="Bus not found"
        )

    return bus


@router.put("/buses/{bus_id}")
def edit_bus(
    bus_id: int,
    bus: BusCreate,
    db: Session = Depends(get_db)
):
    try:
        updated_bus = update_bus(db, bus_id, bus)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Bus number or registration number already exists"
        )

    if updated_bus is None:
        raise HTTPException(
            status_code=404,
            detail="Bus not found"
        )

    return updated_bus


@router.delete("/buses/{bus_id}")
def remove_bus(bus_id: int, db: Session = Depends(get_db)):
    deleted = delete_bus(db, bus_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Bus not found"
        )

    return {"message": "Bus deleted successfully"}
