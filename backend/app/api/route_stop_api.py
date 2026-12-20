from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.route_stop import RouteStopCreate
from app.services.route_stop_service import (
    create_route_stop,
    get_all_route_stops,
    get_route_stop_by_id,
    get_stops_by_route,
    update_route_stop,
    delete_route_stop
)


router = APIRouter(tags=["Route Stops Management"])


@router.post("/route-stops")
def create_stop(
    data: RouteStopCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_route_stop(db, data)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Stop order already exists or route is invalid"
        )


@router.get("/route-stops")
def get_all_stops(db: Session = Depends(get_db)):
    return get_all_route_stops(db)


@router.get("/route-stops/{stop_id}")
def get_stop(
    stop_id: int,
    db: Session = Depends(get_db)
):
    stop = get_route_stop_by_id(db, stop_id)

    if stop is None:
        raise HTTPException(
            status_code=404,
            detail="Route stop not found"
        )

    return stop


@router.get("/routes/{route_id}/stops")
def get_route_stops(
    route_id: int,
    db: Session = Depends(get_db)
):
    return get_stops_by_route(db, route_id)


@router.put("/route-stops/{stop_id}")
def update_stop(
    stop_id: int,
    data: RouteStopCreate,
    db: Session = Depends(get_db)
):
    try:
        stop = update_route_stop(db, stop_id, data)

        if stop is None:
            raise HTTPException(
                status_code=404,
                detail="Route stop not found"
            )

        return stop

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Stop order already exists or route is invalid"
        )


@router.delete("/route-stops/{stop_id}")
def delete_stop(
    stop_id: int,
    db: Session = Depends(get_db)
):
    try:
        deleted = delete_route_stop(db, stop_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Route stop not found"
            )

        return {
            "message": "Route stop deleted successfully"
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Route stop is linked to another record"
        )