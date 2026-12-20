from sqlalchemy import Column, Integer, ForeignKey
from app.database.db import Base


class BusDriver(Base):
    __tablename__ = "bus_drivers"

    id = Column(Integer, primary_key=True, index=True)

    bus_id = Column(
        Integer,
        ForeignKey("buses.id"),
        unique=True,
        nullable=False
    )

    driver_id = Column(
        Integer,
        ForeignKey("drivers.id"),
        unique=True,
        nullable=False
    )