from sqlmodel import Session, select
from database.db import get_session
from models.stu_model import Students, StudentUpdate
from fastapi import Depends


def get_student_login(login_data: dict, session: Session):
    student = session.exec(
        select(Students).where(Students.email == login_data["email"])
    ).first()
    return student


def get_stu_email(email: str, session: Session):
    student = session.exec(select(Students).where(Students.email == email)).first()
    return student


def get_stu_list(session: Session):
    result = session.exec(select(Students)).all()
    return result


def get_stu_with_id(stu_id: int, session: Session):
    student = session.get(Students, stu_id)
    return student


def insert_stu(student: Students, session: Session):
    session.add(student)
    session.commit()
    session.refresh(student)
    return student


def update_stu(student: Students, session: Session):
    session.add(student)
    session.commit()
    session.refresh(student)
    return student


def delete_stu(stu_id: int, session: Session):
    # stu = session.get(Students, stu_id)
    stu = get_stu_with_id(stu_id, session)

    session.delete(stu)
    session.commit()
