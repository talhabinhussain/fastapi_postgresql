from sqlmodel import Field, SQLModel
from sqlalchemy import Column, VARCHAR, Identity, Integer


# this is work as a ORM
class Students(SQLModel, table=True):
    id: int | None = Field(
        default=None, sa_column=Column(Integer, Identity(), primary_key=True)
    )
    name: str = Field(sa_column=Column(VARCHAR(225), nullable=False))
    email: str = Field(sa_column=Column(VARCHAR(225), nullable=False, unique=True))
    password: str = Field(sa_column=Column(VARCHAR(225), nullable=False))
    roll_num: int = Field(sa_column=Column(Integer, nullable=False, unique=True))

    phone_num: str = Field(sa_column=Column(VARCHAR(15), nullable=True))


#  this is work as a pyantic model
class StudentCreate(SQLModel):
    """Model for creating students (without id - auto-generated)"""

    name: str
    email: str
    password: str | int
    roll_num: int
    phone_num: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "talha",
                    "email": "talha@gmail.com",
                    "password": "",
                    "roll_num": 1,
                    "phone_num": "0324283821",
                }
            ]
        }
    }


class StudentUpdate(SQLModel):
    name: str | None = None
    email: str | None = None
    password: str | int | None = None
    roll_num: int | None = None
    phone_num: str | None = None


class StudentUpdateField(SQLModel):
    name: str | None = None
    email: str | None = None
    password: str | int | None = None
    roll_num: int | None = None
    phone_num: str | None = None


class LoginStudent(SQLModel):
    email: str
    password: str
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "email": "talha@gmail.com",
                    "password": "talha123",
                }
            ]
        }
    }


class StudentRead(SQLModel):
    id: int
    name: str
    email: str
    roll_num: int
    phone_num: str


# Request Model  →  Validate Data
# Database Model →  Store Data
# Response Model →  Return Clean Data
