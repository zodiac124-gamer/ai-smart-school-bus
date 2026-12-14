
from sqlalchemy.orm import Session
from app.models.route import Route
from app.schemas.route import RouteCreate


def create_route(db: Session, route: RouteCreate):
    new_route = Route(
        route_name=route.route_name,
        start_location=route.start_location,
        end_location=route.end_location,
        distance_km=route.distance_km,
        estimated_duration=route.estimated_duration,
        status=route.status
    )

    db.add(new_route)
    db.commit()
    db.refresh(new_route)

    return new_route


def get_all_routes(db: Session):
    return db.query(Route).all()


def get_route_by_id(db: Session, route_id: int):
    return db.query(Route).filter(
        Route.id == route_id
    ).first()


def update_route(db: Session, route_id: int, route: RouteCreate):
    existing_route = get_route_by_id(db, route_id)

    if existing_route is None:
        return None

    existing_route.route_name = route.route_name
    existing_route.start_location = route.start_location
    existing_route.end_location = route.end_location
    existing_route.distance_km = route.distance_km
    existing_route.estimated_duration = route.estimated_duration
    existing_route.status = route.status

    db.commit()
    db.refresh(existing_route)

    return existing_route


def delete_route(db: Session, route_id: int):
    existing_route = get_route_by_id(db, route_id)

    if existing_route is None:
        return False

    db.delete(existing_route)
    db.commit()

    return True
