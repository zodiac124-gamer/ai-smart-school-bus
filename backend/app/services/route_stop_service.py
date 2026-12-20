from sqlalchemy.orm import Session
from app.models.route import Route
from app.models.route_stop import RouteStop
from app.schemas.route_stop import RouteStopCreate


def create_route_stop(db: Session, data: RouteStopCreate):
    route = db.query(Route).filter(
        Route.id == data.route_id
    ).first()

    if route is None:
        raise ValueError("Route not found")

    new_stop = RouteStop(
        route_id=data.route_id,
        stop_name=data.stop_name,
        latitude=data.latitude,
        longitude=data.longitude,
        stop_order=data.stop_order
    )

    db.add(new_stop)
    db.commit()
    db.refresh(new_stop)

    return new_stop


def get_all_route_stops(db: Session):
    return db.query(RouteStop).order_by(
        RouteStop.route_id,
        RouteStop.stop_order
    ).all()


def get_route_stop_by_id(db: Session, stop_id: int):
    return db.query(RouteStop).filter(
        RouteStop.id == stop_id
    ).first()


def get_stops_by_route(db: Session, route_id: int):
    return db.query(RouteStop).filter(
        RouteStop.route_id == route_id
    ).order_by(
        RouteStop.stop_order
    ).all()


def update_route_stop(
    db: Session,
    stop_id: int,
    data: RouteStopCreate
):
    stop = get_route_stop_by_id(db, stop_id)

    if stop is None:
        return None

    route = db.query(Route).filter(
        Route.id == data.route_id
    ).first()

    if route is None:
        raise ValueError("Route not found")

    stop.route_id = data.route_id
    stop.stop_name = data.stop_name
    stop.latitude = data.latitude
    stop.longitude = data.longitude
    stop.stop_order = data.stop_order

    db.commit()
    db.refresh(stop)

    return stop


def delete_route_stop(db: Session, stop_id: int):
    stop = get_route_stop_by_id(db, stop_id)

    if stop is None:
        return False

    db.delete(stop)
    db.commit()

    return True