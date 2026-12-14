
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.route import RouteCreate
from app.services.route_service import (
    create_route,
    get_all_routes,
    get_route_by_id,
    update_route,
    delete_route,
)

router = APIRouter(tags=["Route Management"])


@router.post("/routes")
def add_route(route: RouteCreate, db: Session = Depends(get_db)):
    try:
        return create_route(db, route)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Route name already exists"
        )


@router.get("/routes")
def get_routes(db: Session = Depends(get_db)):
    return get_all_routes(db)


@router.get("/routes/{route_id}")
def get_route(route_id: int, db: Session = Depends(get_db)):
    route = get_route_by_id(db, route_id)

    if route is None:
        raise HTTPException(
            status_code=404,
            detail="Route not found"
        )

    return route


@router.put("/routes/{route_id}")
def edit_route(
    route_id: int,
    route: RouteCreate,
    db: Session = Depends(get_db)
):
    try:
        updated_route = update_route(db, route_id, route)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Route name already exists"
        )

    if updated_route is None:
        raise HTTPException(
            status_code=404,
            detail="Route not found"
        )

    return updated_route


@router.delete("/routes/{route_id}")
def remove_route(route_id: int, db: Session = Depends(get_db)):
    deleted = delete_route(db, route_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Route not found"
        )

    return {"message": "Route deleted successfully"}
