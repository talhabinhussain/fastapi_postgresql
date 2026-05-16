from fastapi import APIRouter, Depends
from database.db import get_session


router = APIRouter()


@router.get("/course")
def get_course(session=Depends(get_session)):

    return ["Python", "Next.JS"]


@router.post("/post/course")
def post_course(session=Depends(get_session)):

    return "FastAPI"


@router.put("/add/course")
def add_course(session=Depends(get_session)):
    return ["FastAPI", "Postgresql"]


@router.delete("/delete/course")
def delete_course(session=Depends(get_session)):

    return "Next.JS"
