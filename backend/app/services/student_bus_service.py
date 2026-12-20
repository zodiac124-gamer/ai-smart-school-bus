from sqlalchemy.orm import Session

from app.models.student import Student
from app.models.bus import Bus
from app.models.route import Route
from app.models.route_stop import RouteStop
from app.models.bus_route import BusRoute
from app.models.student_bus import StudentBus
from app.schemas.student_bus import StudentBusCreate


def assign_student(db: Session, data: StudentBusCreate):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if student is None:
        raise ValueError("Student not found")

    bus = db.query(Bus).filter(
        Bus.id == data.bus_id
    ).with_for_update().first()

    if bus is None:
        raise ValueError("Bus not found")

    if bus.status != "Active":
        raise ValueError("Bus is not active")

    stop = db.query(RouteStop).filter(
        RouteStop.id == data.stop_id
    ).first()

    if stop is None:
        raise ValueError("Route stop not found")

    bus_route = db.query(BusRoute).filter(
        BusRoute.bus_id == data.bus_id
    ).first()

    if bus_route is None:
        raise ValueError("Bus has no assigned route")

    route = db.query(Route).filter(
        Route.id == bus_route.route_id
    ).first()

    if route is None:
        raise ValueError("Route not found")

    if route.status != "Active":
        raise ValueError("Route is not active")

    if stop.route_id != bus_route.route_id:
        raise ValueError(
            "Boarding point does not belong to the bus route"
        )

    existing_assignment = db.query(StudentBus).filter(
        StudentBus.student_id == data.student_id
    ).first()

    if existing_assignment is not None:
        raise ValueError("Student already has a bus assignment")

    assigned_count = db.query(StudentBus).filter(
        StudentBus.bus_id == data.bus_id
    ).count()

    if assigned_count >= bus.capacity:
        raise ValueError("Bus capacity is full")

    new_assignment = StudentBus(
        student_id=data.student_id,
        bus_id=data.bus_id,
        stop_id=data.stop_id
    )

    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)

    return new_assignment


def get_all_assignments(db: Session):
    return db.query(StudentBus).all()


def get_assignment_by_student(
    db: Session,
    student_id: int
):
    return db.query(StudentBus).filter(
        StudentBus.student_id == student_id
    ).first()


def get_students_by_bus(db: Session, bus_id: int):
    return db.query(Student).join(
        StudentBus,
        Student.id == StudentBus.student_id
    ).filter(
        StudentBus.bus_id == bus_id
    ).all()


def get_students_by_stop(db: Session, stop_id: int):
    return db.query(Student).join(
        StudentBus,
        Student.id == StudentBus.student_id
    ).filter(
        StudentBus.stop_id == stop_id
    ).all()


def delete_assignment(db: Session, assignment_id: int):
    assignment = db.query(StudentBus).filter(
        StudentBus.id == assignment_id
    ).first()

    if assignment is None:
        return False

    db.delete(assignment)
    db.commit()

    return True