from sqlmodel import SQLModel, Field
from sqlalchemy import Column, VARCHAR, Integer, Identity


class Course(SQLModel, table=True):
    id: int | None = Field(
        default=None, sa_column=Column(Integer, Identity(), primary_key=True)
    )
    course_name: str = Field(sa_column=Column(VARCHAR(255), nullable=False))
    course_detail: str | None = None


class CourseCreate(SQLModel):
    course_name: str = None
    course_detail: str = None
