from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from database.db import get_session
from services.stu_services import get_student_by_emial
from utils.token_lib import decode_token


oauth = OAuth2PasswordBearer(tokenUrl="/student/login")


def get_autherization(token=Depends(oauth), session=Depends(get_session)):
    # token = request.headers.get("authorization")

    execption = HTTPException(
        status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credientials"
    )
    # print(request.headers.get("authorization"))
    if token is None:
        raise execption
    # print(f"\n\n {token}\n")

    # token = token[7:]
    # print(token)

    payload = decode_token(token)

    email = payload.get("email")

    if email is None:
        raise execption

    if payload is None:
        raise execption

    # print(f"\n\n {payload}\n")

    authorize_student = get_student_by_emial(email, session)

    return authorize_student
    # return True


def verify_self(student_id: int, authorize_student=Depends(get_autherization)):
    # print()

    if authorize_student.role == "admin":
        return authorize_student

    if student_id != authorize_student.id:
        raise HTTPException(status_code=403, detail="You can only access your own data")
    return authorize_student
