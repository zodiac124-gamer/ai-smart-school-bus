
from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate


def create_student(db: Session, student: StudentCreate):
    new_student = Student(
        name=student.name,
        class_name=student.class_name,
        stop=student.stop
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()


def update_student(db: Session, student_id: int, student: StudentCreate):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if existing_student is None:
        return None

    existing_student.name = student.name
    existing_student.class_name = student.class_name
    existing_student.stop = student.stop

    db.commit()
    db.refresh(existing_student)

    return existing_student


def delete_student(db: Session, student_id: int):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if existing_student is None:
        return False

    db.delete(existing_student)
    db.commit()

    return True