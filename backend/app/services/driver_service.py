
from sqlalchemy.orm import Session
from app.models.driver import Driver
from app.schemas.driver import DriverCreate


def create_driver(db: Session, driver: DriverCreate):
    new_driver = Driver(
        name=driver.name,
        phone=driver.phone,
        license_number=driver.license_number,
        experience=driver.experience,
        status=driver.status
    )

    db.add(new_driver)
    db.commit()
    db.refresh(new_driver)

    return new_driver


def get_all_drivers(db: Session):
    return db.query(Driver).all()


def get_driver_by_id(db: Session, driver_id: int):
    return db.query(Driver).filter(
        Driver.id == driver_id
    ).first()


def update_driver(db: Session, driver_id: int, driver: DriverCreate):
    existing_driver = get_driver_by_id(db, driver_id)

    if existing_driver is None:
        return None

    existing_driver.name = driver.name
    existing_driver.phone = driver.phone
    existing_driver.license_number = driver.license_number
    existing_driver.experience = driver.experience
    existing_driver.status = driver.status

    db.commit()
    db.refresh(existing_driver)

    return existing_driver


def delete_driver(db: Session, driver_id: int):
    existing_driver = get_driver_by_id(db, driver_id)

    if existing_driver is None:
        return False

    db.delete(existing_driver)
    db.commit()

    return True
