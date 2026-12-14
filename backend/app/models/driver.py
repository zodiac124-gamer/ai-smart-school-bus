
from sqlalchemy import Column, Integer, String
from app.database.db import Base


class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    license_number = Column(String, unique=True, nullable=False)
    experience = Column(Integer, nullable=False)
    status = Column(String, default="Active", nullable=False)
