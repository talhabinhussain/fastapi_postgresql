from fastapi import FastAPI
from sqlmodel import SQLModel
from database.db import db_client
from routes.stu_routes import router as stu_router
from routes.course_routes import router as course_router


app = FastAPI()

app.include_router(stu_router)
app.include_router(course_router)


@app.on_event("startup")
def on_startup():
    # Create tables if they don't exist (useful for development)
    SQLModel.metadata.create_all(db_client)


@app.get("/health")
def get_health():
    return "Server is running"
