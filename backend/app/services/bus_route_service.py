from sqlalchemy.orm import Session
from app.models.bus import Bus
from app.models.route import Route
from app.models.bus_route import BusRoute
from app.schemas.bus_route import BusRouteCreate


def assign_route(db: Session, data: BusRouteCreate):
    bus = db.query(Bus).filter(
        Bus.id == data.bus_id
    ).first()

    if bus is None:
        raise ValueError("Bus not found")

    route = db.query(Route).filter(
        Route.id == data.route_id
    ).first()

    if route is None:
        raise ValueError("Route not found")

    if bus.status != "Active":
        raise ValueError("Bus is not active")

    if route.status != "Active":
        raise ValueError("Route is not active")

    new_assignment = BusRoute(
        bus_id=data.bus_id,
        route_id=data.route_id
    )

    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)

    return new_assignment


def get_all_assignments(db: Session):
    return db.query(BusRoute).all()


def get_route_by_bus(db: Session, bus_id: int):
    return db.query(Route).join(
        BusRoute, Route.id == BusRoute.route_id
    ).filter(
        BusRoute.bus_id == bus_id
    ).first()


def get_buses_by_route(db: Session, route_id: int):
    return db.query(Bus).join(
        BusRoute, Bus.id == BusRoute.bus_id
    ).filter(
        BusRoute.route_id == route_id
    ).all()


def delete_assignment(db: Session, assignment_id: int):
    assignment = db.query(BusRoute).filter(
        BusRoute.id == assignment_id
    ).first()

    if assignment is None:
        return False

    db.delete(assignment)
    db.commit()

    return True