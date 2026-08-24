import uuid
from datetime import datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, declared_attr, relationship
from sqlalchemy import ForeignKey
import re


class DateTimeMixin:
    create_at: Mapped[datetime] = mapped_column(default=datetime.now())
    update_at: Mapped[datetime] = mapped_column(default=datetime.now(), onupdate=datetime.now())


# class UUIDMixin:
#     id: Mapped[uuid.uuid4] = mapped_column(primary_key=True, autoincrement=True)


class IDMixin:
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)


class Base(DeclarativeBase):

    @declared_attr
    def __tablename__(cls):
        return re.sub(
            r"(?<!^)(?=[A-Z])",
            "_",
            cls.__name__
        ).lower()

    def __repr__(self):
        """
        <ClassName(id=<int>)>
        """
        return (
            f"<{self.__class__.__name__}"
            f"(id={getattr(self, 'id', None)})>"
        )

class UserToCourse(Base):
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"), primary_key=True)


class Users(Base, DateTimeMixin, IDMixin):
    username: Mapped[str] = mapped_column(nullable=False)

    course: Mapped[list["Courses"]] = relationship(back_populates="user", secondary="user_to_course")


class Courses(Base, DateTimeMixin, IDMixin):
    title: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str | None] = mapped_column(nullable=True)

    teacher_id: Mapped[int] = mapped_column(ForeignKey("teacher.id"))
    teacher: Mapped["Teacher"] = relationship(back_populates="courses")

    user: Mapped[list["Users"]] = relationship(back_populates="course", secondary="user_to_course")


class Teacher(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(nullable=False)
    exp: Mapped[int] = mapped_column(nullable=False)
    salary: Mapped[int] = mapped_column(nullable=False)

    courses: Mapped[list["Courses"]] = relationship(back_populates="teacher")

