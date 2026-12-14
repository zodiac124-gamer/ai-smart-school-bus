from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from app.database.db import Base


class ParentStudent(Base):
    __tablename__ = "parent_students"

    id = Column(Integer, primary_key=True, index=True)

    parent_id = Column(
        Integer,
        ForeignKey("parents.id"),
        nullable=False
    )

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "parent_id",
            "student_id",
            name="unique_parent_student"
        ),
    )