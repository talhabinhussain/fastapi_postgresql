from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from database.db import get_session
from services.stu_services import (
    create_stu,
    edit_student_field,
    get_stu_list,
    get_student_by_id,
    edit_student,
    # edit_student_field,
    remove_stu,
)
from models.stu_model import StudentCreate, StudentUpdateField, Students, StudentUpdate


router = APIRouter()


@router.get("/")
def greet():
    return {"message": "Welcome to Student management System"}


@router.get("/student")
def get_student_list(session=Depends(get_session)):
    result = get_stu_list(session)
    return result


@router.get("/student/{id}")
def stu_with_id(id: int, session=Depends(get_session)) -> Students:
    result = get_student_by_id(id, session)
    return result


@router.post("/post/student", response_model=Students)
def add_stu(student: StudentCreate, session=Depends(get_session)):

    result = create_stu(student, session)
    # return result
    return JSONResponse(
        status_code=status.HTTP_201_CREATED, content="student is created successfully"
    )


@router.put("/student/update/{stu_id}")
def update_stuednt(stu_id: int, student: StudentUpdate, session=Depends(get_session)):

    result = edit_student(stu_id, student, session)

    return result


@router.patch("/student/update/field/{stu_id}")
def update_stu_field(
    stu_id: int, student: StudentUpdateField, session=Depends(get_session)
):
    result = edit_student_field(stu_id=stu_id, student=student, session=session)
    return result


@router.delete("/student_delete/{stu_id}")
def delete_stu(stu_id: int, session=Depends(get_session)):

    result = remove_stu(stu_id, session)
    return result
