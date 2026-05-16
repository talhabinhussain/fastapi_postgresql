from fastapi import HTTPException
from sqlmodel import Session
from exceptions.stu_duplicate_excep import StudentDuplicateException
from exceptions.stu_not_found import StudentNotFound
from models.stu_model import Students, StudentCreate, StudentUpdate, StudentUpdateField
from sqlalchemy.exc import IntegrityError
from repository.stu_repo import (
    get_stu_list,
    get_stu_with_id,
    update_stu,
    delete_stu,
    insert_stu,
)


def get_students(session: Session):
    result = get_stu_list(session)
    return result


def get_student_by_id(stu_id: int, session: Session):
    result = get_stu_with_id(stu_id=stu_id, session=session)

    if not result:
        raise StudentNotFound()

    return result


def create_stu(student: StudentCreate, session: Session):

    try:
        stu_data = Students(**student.model_dump())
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

        for key, value in student_data.items():
            setattr(db_student, key, value)

        db_student = update_stu(db_student, session)
        # return db_student
        return f"student {db_student.name} was updated "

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
