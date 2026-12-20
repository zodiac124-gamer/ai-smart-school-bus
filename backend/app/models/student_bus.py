from sqlalchemy import Column, Integer, ForeignKey
from app.database.db import Base


class StudentBus(Base):
    __tablename__ = "student_buses"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True,
        nullable=False
    )

    bus_id = Column(
        Integer,
        ForeignKey("buses.id"),
        nullable=False
    )

    stop_id = Column(
        Integer,
        ForeignKey("route_stops.id"),
        nullable=False
    )