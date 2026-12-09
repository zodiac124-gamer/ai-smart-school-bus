
from sqlalchemy.orm import Session
from app.models.bus import Bus
from app.schemas.bus import BusCreate


def create_bus(db: Session, bus: BusCreate):
    new_bus = Bus(
        bus_number=bus.bus_number,
        registration_number=bus.registration_number,
        capacity=bus.capacity,
        status=bus.status
    )

    db.add(new_bus)
    db.commit()
    db.refresh(new_bus)

    return new_bus


def get_all_buses(db: Session):
    return db.query(Bus).all()


def get_bus_by_id(db: Session, bus_id: int):
    return db.query(Bus).filter(Bus.id == bus_id).first()


def update_bus(db: Session, bus_id: int, bus: BusCreate):
    existing_bus = get_bus_by_id(db, bus_id)

    if existing_bus is None:
        return None

    existing_bus.bus_number = bus.bus_number
    existing_bus.registration_number = bus.registration_number
    existing_bus.capacity = bus.capacity
    existing_bus.status = bus.status

    db.commit()
    db.refresh(existing_bus)

    return existing_bus


def delete_bus(db: Session, bus_id: int):
    existing_bus = get_bus_by_id(db, bus_id)

    if existing_bus is None:
        return False

    db.delete(existing_bus)
    db.commit()

    return True
