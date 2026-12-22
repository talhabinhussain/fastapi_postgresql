from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse

from database.db import get_session
from models.stu_model import (
    LoginStudent,
    StudentCreate,
    StudentRead,
    Students,
    StudentUpdate,
    StudentUpdateField,
    Token,
)
from services.stu_services import (
    create_stu,
    edit_student,
    edit_student_field,
    get_stu_list,
    get_student_by_id,
    get_students,
    login_user,
    # edit_student_field,
    remove_stu,
)
from utils.depnd import get_autherization, verify_self

router = APIRouter(prefix="/student", dependencies=[Depends(get_autherization)])
public_router = APIRouter(prefix="/student")


@public_router.post("/login", response_model=Token)
def auth_stu(stu_data: LoginStudent, session=Depends(get_session)):
    return login_user(stu_data, session)


@router.get("/")
def greet():
    return {"message": "Welcome to Student management System"}


@router.get("/student", response_model=list[StudentRead])
def get_student_list(
    session=Depends(get_session),
    authorize_student=Depends(get_autherization),
):

    # print(authorize_student)
    if authorize_student.role == "admin":
        result = get_students(session)
        return result
    return [authorize_student]

    # result = get_stu_list(session)
    # return result


@router.get("/student/{student_id}", response_model=StudentRead)
def stu_with_id(
    student_id: int,
    session=Depends(get_session),
    authorize_student=Depends(verify_self),
) -> Students:

    result = get_student_by_id(student_id, session)
    return result


@public_router.post("/add", response_model=StudentRead)
def add_stu(student: StudentCreate, session=Depends(get_session)):

    result = create_stu(student, session)
    # return result
    return JSONResponse(
        status_code=status.HTTP_201_CREATED, content="student is created successfully"
    )


# update student with id


@router.put("/update/{student_id}", response_model=StudentRead)
def update_stuednt(
    student_id: int,
    student: StudentUpdate,
    session=Depends(get_session),
    authorize_student=Depends(verify_self),
):

    result = edit_student(student_id, student, session)

    return result


# update student field with id


@router.patch("/update/field/{student_id}", response_model=StudentRead)
def update_stu_field(
    student_id: int,
    student: StudentUpdateField,
    session=Depends(get_session),
    authorize_student=Depends(verify_self),
):
    result = edit_student_field(student_id, student, session)
    return result


# delete student with id


@router.delete("/delete/{student_id}", response_model=StudentRead)
def delete_stu(
    student_id: int,
    session=Depends(get_session),
    authorize_student=Depends(verify_self),
):

    result = remove_stu(student_id, session)
    return result
