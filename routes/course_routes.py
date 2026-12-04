from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlmodel import Session

from database.db import get_session
from models.course_model import Course, CourseCreate
from utils.depnd import get_autherization

router = APIRouter(prefix="/course", dependencies=[Depends(get_autherization)])


@router.get("")
def get_course(session=Depends(get_session)):

    return ["Python", "Next.JS"]


@router.get("/get/{course_id}")
def post_course(course_id: int, session=Depends(get_session)):

    course = session.get(Course, course_id)

    return course

    # return "FastAPI"


@router.post("/add")
def add_course(course: CourseCreate, session: Session = Depends(get_session)):
    # return ["FastAPI", "Postgresql"]

    course_data = Course(**course.model_dump())

    session.add(course_data)
    session.commit()
    session.refresh(course_data)

    return JSONResponse(status_code=201, content="Course added successfuly")


@router.delete("/delete")
def delete_course(session=Depends(get_session)):

    return "Next.JS"
