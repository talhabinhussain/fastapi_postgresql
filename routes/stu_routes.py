from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from database.db import get_session
from services.stu_services import (
    create_stu,
    edit_student_field,
    get_stu_list,
    get_student_by_id,
    edit_student,
    login_user,
    # edit_student_field,
    remove_stu,
)
from models.stu_model import (
    LoginStudent,
    StudentCreate,
    StudentRead,
    StudentUpdateField,
    Students,
    StudentUpdate,
)
from utils.depnd import get_autherization


router = APIRouter(prefix="/student", dependencies=[Depends(get_autherization)])
public_router = APIRouter(prefix="/student")


@public_router.post("/login")
def auth_stu(stu_data: LoginStudent, session=Depends(get_session)):
    return login_user(stu_data, session)


@router.get("/")
def greet():
    return {"message": "Welcome to Student management System"}


@router.get("/student", response_model=list[StudentRead])
def get_student_list(session=Depends(get_session)):
    result = get_stu_list(session)
    return result


@router.get("/student/{student_id}", response_model=StudentRead)
def stu_with_id(
    student_id: int, session=Depends(get_session), authorize=Depends(get_autherization)
) -> Students:
    if student_id != authorize.id:
        raise HTTPException(status_code=403, detail="You can only access your own data")
    result = get_student_by_id(student_id, session)
    return result


@router.post("/add", response_model=StudentRead)
def add_stu(student: StudentCreate, session=Depends(get_session)):

    result = create_stu(student, session)
    # return result
    return JSONResponse(
        status_code=status.HTTP_201_CREATED, content="student is created successfully"
    )


# update student with id


@router.put("/update/{stu_id}", response_model=StudentRead)
def update_stuednt(stu_id: int, student: StudentUpdate, session=Depends(get_session)):

    result = edit_student(stu_id, student, session)

    return result


# update student field with id


@router.patch("/update/field/{stu_id}")
def update_stu_field(
    stu_id: int, student: StudentUpdateField, session=Depends(get_session)
):
    result = edit_student_field(stu_id=stu_id, student=student, session=session)
    return result


# delete student with id


@router.delete("/delete/{stu_id}", response_model=StudentRead)
def delete_stu(stu_id: int, session=Depends(get_session)):

    result = remove_stu(stu_id, session)
    return result
