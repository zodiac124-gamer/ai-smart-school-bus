
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.driver import DriverCreate
from app.services.driver_service import (
    create_driver,
    get_all_drivers,
    get_driver_by_id,
    update_driver,
    delete_driver,
)

router = APIRouter(tags=["Driver Management"])


@router.post("/drivers")
def add_driver(driver: DriverCreate, db: Session = Depends(get_db)):
    try:
        return create_driver(db, driver)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Driver licence number already exists"
        )


@router.get("/drivers")
def get_drivers(db: Session = Depends(get_db)):
    return get_all_drivers(db)


@router.get("/drivers/{driver_id}")
def get_driver(driver_id: int, db: Session = Depends(get_db)):
    driver = get_driver_by_id(db, driver_id)

    if driver is None:
        raise HTTPException(
            status_code=404,
            detail="Driver not found"
        )

    return driver


@router.put("/drivers/{driver_id}")
def edit_driver(
    driver_id: int,
    driver: DriverCreate,
    db: Session = Depends(get_db)
):
    try:
        updated_driver = update_driver(db, driver_id, driver)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Driver licence number already exists"
        )

    if updated_driver is None:
        raise HTTPException(
            status_code=404,
            detail="Driver not found"
        )

    return updated_driver


@router.delete("/drivers/{driver_id}")
def remove_driver(driver_id: int, db: Session = Depends(get_db)):
    deleted = delete_driver(db, driver_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Driver not found"
        )

    return {"message": "Driver deleted successfully"}
