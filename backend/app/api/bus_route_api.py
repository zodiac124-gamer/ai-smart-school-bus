from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.bus_route import BusRouteCreate
from app.services.bus_route_service import (
    assign_route,
    get_all_assignments,
    get_route_by_bus,
    get_buses_by_route,
    delete_assignment
)


router = APIRouter(tags=["Bus-Route Management"])


@router.post("/bus-routes")
def create_assignment(
    data: BusRouteCreate,
    db: Session = Depends(get_db)
):
    try:
        return assign_route(db, data)

    except ValueError as error:
        message = str(error)

        if message in ("Bus not found", "Route not found"):
            raise HTTPException(
                status_code=404,
                detail=message
            )

        raise HTTPException(
            status_code=400,
            detail=message
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Bus already has a route or assignment is invalid"
        )


@router.get("/bus-routes")
def get_assignments(db: Session = Depends(get_db)):
    return get_all_assignments(db)


@router.get("/buses/{bus_id}/route")
def get_assigned_route(
    bus_id: int,
    db: Session = Depends(get_db)
):
    route = get_route_by_bus(db, bus_id)

    if route is None:
        raise HTTPException(
            status_code=404,
            detail="No route assigned to this bus"
        )

    return route


@router.get("/routes/{route_id}/buses")
def get_assigned_buses(
    route_id: int,
    db: Session = Depends(get_db)
):
    return get_buses_by_route(db, route_id)


@router.delete("/bus-routes/{assignment_id}")
def remove_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_assignment(db, assignment_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Assignment not found"
        )

    return {
        "message": "Assignment deleted successfully"
    }