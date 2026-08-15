from datetime import timedelta

from fastapi import HTTPException
from sqlmodel import Session, select
from exceptions.stu_duplicate_excep import StudentDuplicateException
from exceptions.stu_not_found import StudentNotFound
from models.stu_model import (
    LoginStudent,
    StudentRead,
    Students,
    StudentCreate,
    StudentUpdate,
    StudentUpdateField,
)
from sqlalchemy.exc import IntegrityError
from repository.stu_repo import (
    get_stu_email,
    get_stu_list,
    get_stu_with_id,
    get_student_login,
    update_stu,
    delete_stu,
    insert_stu,
)
from utils.hashing_lib import hash_password, verify_password
from utils.token_lib import create_token


def get_students(session: Session):
    result = get_stu_list(session)
    return result


def login_user(login_user: LoginStudent, session: Session):

    # db_user = session.exec(
    #     select(Students).where(Students.email == login_user.email)
    # ).first()

    db_user = get_student_login(login_user.model_dump(), session)

    if db_user is None:
        raise HTTPException(status_code=400, detail="Invalid email address")

    if not verify_password(login_user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid Password")

    token = create_token((StudentRead(**db_user.model_dump())).model_dump())

    return {"access_token": token, "student": StudentRead(**db_user.model_dump())}


def get_student_by_emial(email: str, session: Session):
    result = get_stu_email(email, session=session)

    if not result:
        raise StudentNotFound()

    return result


def get_student_by_id(stu_id: int, session: Session):
    result = get_stu_with_id(stu_id=stu_id, session=session)

    if not result:
        raise StudentNotFound()

    return result


def create_stu(student: StudentCreate, session: Session):

    try:
        stu_data = Students(**student.model_dump())
        # print(" Before Hash:", stu_data.password)
        stu_data.password = hash_password(stu_data.password)
        # print(" After Hash:", stu_data.password)
        stu_data = insert_stu(stu_data, session)

        return stu_data
    except IntegrityError as ex:
        raise StudentDuplicateException()


def edit_student(stu_id: int, student: StudentUpdate, session: Session):
    try:
        db_student = get_stu_with_id(stu_id=stu_id, session=session)
        if not db_student:
            raise StudentNotFound()

        student_data = student.model_dump(exclude_unset=True)

        if "password" in student_data and student_data["password"] is not None:
            student_data["password"] = hash_password(str(student_data["password"]))

        for key, value in student_data.items():
            setattr(db_student, key, value)
        db_student = update_stu(db_student, session)

        return db_student

    except IntegrityError as ex:
        raise StudentDuplicateException()


def edit_student_field(stu_id: int, student: StudentUpdateField, session: Session):
    try:
        db_student = get_stu_with_id(stu_id, session)
        if not db_student:
            raise StudentNotFound()

        student_data = student.model_dump(exclude_unset=True)

        if "password" in student_data and student_data["password"] is not None:
            student_data["password"] = hash_password(str(student_data["password"]))

        for key, value in student_data.items():
            setattr(db_student, key, value)

        db_student = update_stu(db_student, session)
        # return f"student {db_student.name} was updated "
        return db_student

    except IntegrityError as ex:
        raise StudentDuplicateException()


def remove_stu(stu_id: int, session: Session):
    try:
        db_student = get_stu_with_id(stu_id, session)

        if not db_student:
            raise StudentNotFound()

        delete_stu(stu_id, session)

        return f"student {db_student.name} deleted"

    except StudentNotFound as ex:
        raise ex

    except Exception as ex:
        raise HTTPException(
            status_code=500, detail="Error in delete operation, please try again"
        )
