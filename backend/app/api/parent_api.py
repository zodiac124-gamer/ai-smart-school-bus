
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.db import get_db
from app.schemas.parent import ParentCreate
from app.services.parent_service import (
    create_parent,
    get_all_parents,
    get_parent_by_id,
    update_parent,
    delete_parent,
)

router = APIRouter(tags=["Parent Management"])


@router.post("/parents")
def add_parent(parent: ParentCreate, db: Session = Depends(get_db)):
    try:
        return create_parent(db, parent)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Parent phone number or email already exists"
        )


@router.get("/parents")
def get_parents(db: Session = Depends(get_db)):
    return get_all_parents(db)


@router.get("/parents/{parent_id}")
def get_parent(parent_id: int, db: Session = Depends(get_db)):
    parent = get_parent_by_id(db, parent_id)

    if parent is None:
        raise HTTPException(
            status_code=404,
            detail="Parent not found"
        )

    return parent


@router.put("/parents/{parent_id}")
def edit_parent(
    parent_id: int,
    parent: ParentCreate,
    db: Session = Depends(get_db)
):
    try:
        updated_parent = update_parent(db, parent_id, parent)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Parent phone number or email already exists"
        )

    if updated_parent is None:
        raise HTTPException(
            status_code=404,
            detail="Parent not found"
        )

    return updated_parent


@router.delete("/parents/{parent_id}")
def remove_parent(parent_id: int, db: Session = Depends(get_db)):
    deleted = delete_parent(db, parent_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Parent not found"
        )

    return {"message": "Parent deleted successfully"}
