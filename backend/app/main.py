from fastapi import FastAPI
from app.database.db import engine, Base

from app.models.student import Student
from app.models.bus import Bus
from app.models.driver import Driver
from app.models.route import Route
from app.models.parent import Parent
from app.models.parent_student import ParentStudent
from app.models.bus_driver import BusDriver
from app.models.bus_route import BusRoute
from app.models.route_stop import RouteStop
from app.models.student_bus import StudentBus

from app.api.student_api import router as student_router
from app.api.bus_api import router as bus_router
from app.api.driver_api import router as driver_router
from app.api.route_api import router as route_router
from app.api.parent_api import router as parent_router
from app.api.parent_student_api import router as parent_student_router
from app.api.bus_driver_api import router as bus_driver_router
from app.api.bus_route_api import router as bus_route_router
from app.api.route_stop_api import router as route_stop_router
from app.api.student_bus_api import router as student_bus_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Smart School Bus System",
    version="1.0.0"
)


app.include_router(student_router)
app.include_router(bus_router)
app.include_router(driver_router)
app.include_router(route_router)
app.include_router(parent_router)
app.include_router(parent_student_router)
app.include_router(bus_driver_router)
app.include_router(bus_route_router)
app.include_router(route_stop_router)
app.include_router(student_bus_router)


@app.get("/")
def home():
    return {
        "message": "Backend Connected Successfully!",
        "database": "PostgreSQL Connected"
    }