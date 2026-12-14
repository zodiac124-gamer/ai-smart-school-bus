from sqlalchemy.orm import Session

from app.models.parent import Parent
from app.models.student import Student
from app.models.parent_student import ParentStudent
from app.schemas.parent_student import ParentStudentCreate


def link_parent_student(db: Session, data: ParentStudentCreate):

    parent = db.query(Parent).filter(
        Parent.id == data.parent_id
    ).first()

    if parent is None:
        raise ValueError("Parent not found")

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if student is None:
        raise ValueError("Student not found")

    new_link = ParentStudent(
        parent_id=data.parent_id,
        student_id=data.student_id
    )

    db.add(new_link)
    db.commit()
    db.refresh(new_link)

    return new_link


def get_all_links(db: Session):
    return db.query(ParentStudent).all()


def get_students_by_parent(db: Session, parent_id: int):
    return db.query(Student).join(
        ParentStudent,
        Student.id == ParentStudent.student_id
    ).filter(
        ParentStudent.parent_id == parent_id
    ).all()


def get_parents_by_student(db: Session, student_id: int):
    return db.query(Parent).join(
        ParentStudent,
        Parent.id == ParentStudent.parent_id
    ).filter(
        ParentStudent.student_id == student_id
    ).all()


def delete_link(db: Session, link_id: int):

    link = db.query(ParentStudent).filter(
        ParentStudent.id == link_id
    ).first()

    if link is None:
        return False

    db.delete(link)
    db.commit()

    return True