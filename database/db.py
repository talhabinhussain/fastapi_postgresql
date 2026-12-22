from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import os

load_dotenv()


database_url = os.getenv("DATABASE_URL")


db_client = create_engine(database_url, echo=True)


def create_db_and_tables():
    # Create tables if they don't exist (useful for development)
    SQLModel.metadata.create_all(db_client)


def get_session():
    with Session(db_client) as session:
        yield session
