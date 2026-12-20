from sqlalchemy.orm import Session

from app.models.bus import Bus
from app.models.driver import Driver
from app.models.bus_driver import BusDriver
from app.schemas.bus_driver import BusDriverCreate


def assign_driver(db: Session, data: BusDriverCreate):

    bus = db.query(Bus).filter(
        Bus.id == data.bus_id
    ).first()

    if bus is None:
        raise ValueError("Bus not found")

    driver = db.query(Driver).filter(
        Driver.id == data.driver_id
    ).first()

    if driver is None:
        raise ValueError("Driver not found")

    if bus.status != "Active":
        raise ValueError("Bus is not active")

    if driver.status != "Active":
        raise ValueError("Driver is not active")

    new_assignment = BusDriver(
        bus_id=data.bus_id,
        driver_id=data.driver_id
    )

    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)

    return new_assignment


def get_all_assignments(db: Session):
    return db.query(BusDriver).all()


def get_driver_by_bus(db: Session, bus_id: int):

    return db.query(Driver).join(
        BusDriver,
        Driver.id == BusDriver.driver_id
    ).filter(
        BusDriver.bus_id == bus_id
    ).first()


def get_bus_by_driver(db: Session, driver_id: int):

    return db.query(Bus).join(
        BusDriver,
        Bus.id == BusDriver.bus_id
    ).filter(
        BusDriver.driver_id == driver_id
    ).first()


def delete_assignment(db: Session, assignment_id: int):

    assignment = db.query(BusDriver).filter(
        BusDriver.id == assignment_id
    ).first()

    if assignment is None:
        return False

    db.delete(assignment)
    db.commit()

    return True