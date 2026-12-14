
from sqlalchemy import Column, Integer, String, Float
from app.database.db import Base


class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    route_name = Column(String, unique=True, nullable=False)
    start_location = Column(String, nullable=False)
    end_location = Column(String, nullable=False)
    distance_km = Column(Float, nullable=False)
    estimated_duration = Column(Integer, nullable=False)
    status = Column(String, default="Active", nullable=False)
