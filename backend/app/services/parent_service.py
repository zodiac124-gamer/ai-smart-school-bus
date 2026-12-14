
from sqlalchemy.orm import Session
from app.models.parent import Parent
from app.schemas.parent import ParentCreate


def create_parent(db: Session, parent: ParentCreate):
    new_parent = Parent(
        name=parent.name,
        phone=parent.phone,
        email=parent.email,
        address=parent.address,
        status=parent.status
    )

    db.add(new_parent)
    db.commit()
    db.refresh(new_parent)

    return new_parent


def get_all_parents(db: Session):
    return db.query(Parent).all()


def get_parent_by_id(db: Session, parent_id: int):
    return db.query(Parent).filter(
        Parent.id == parent_id
    ).first()


def update_parent(db: Session, parent_id: int, parent: ParentCreate):
    existing_parent = get_parent_by_id(db, parent_id)

    if existing_parent is None:
        return None

    existing_parent.name = parent.name
    existing_parent.phone = parent.phone
    existing_parent.email = parent.email
    existing_parent.address = parent.address
    existing_parent.status = parent.status

    db.commit()
    db.refresh(existing_parent)

    return existing_parent


def delete_parent(db: Session, parent_id: int):
    existing_parent = get_parent_by_id(db, parent_id)

    if existing_parent is None:
        return False

    db.delete(existing_parent)
    db.commit()

    return True
