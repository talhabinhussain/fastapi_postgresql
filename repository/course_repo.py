from fastapi.responses import JSONResponse
from fastapi import status
from sqlmodel import Session, select

from models.course_model import Course


def get_all_course(session: Session):
    all_course = session.exec(select(Course)).all()

    return all_course


def insert_course(course: Course, session: Session):
    session.add(course)
    session.commit()
    session.refresh()
    return JSONResponse(
        status_code=status.HTTP_201_CREATED, content="Course is added Successfully"
    )


def delete_course(id: int, session: Session):
    course = session.get(Course, id)

    session.delete(course)
    session.commit()
