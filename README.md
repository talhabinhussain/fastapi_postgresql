# PG-Python Project

This project is a FastAPI application that demonstrates interaction with a PostgreSQL database using SQLModel. It provides a robust and scalable API for managing student and course information, showcasing best practices for building RESTful APIs with Python, FastAPI, and a relational database.

## Technologies Used

*   **FastAPI**: A modern, fast (high-performance) web framework for building APIs with Python 3.8+ based on standard Python type hints.
*   **SQLModel**: A library for interacting with SQL databases from Python code, with Python objects. It's designed to be compatible with FastAPI and built on top of SQLAlchemy and Pydantic.
*   **PostgreSQL**: A powerful, open-source object-relational database system known for its reliability, feature robustness, and performance.
*   **Uvicorn**: An ASGI server that runs the FastAPI application.
*   **Pydantic**: Used by FastAPI for data validation and serialization.

## Project Structure

The project follows a modular structure to ensure maintainability and scalability:

*   **`main.py`**: The entry point of the FastAPI application. It initializes the app, includes API routers, and sets up the database connection and table creation on startup.
*   **`database/`**:
    *   `db.py`: Contains the database engine and session creation logic.
*   **`models/`**: Defines the SQLModel models for the database tables.
    *   `stu_model.py`: Defines the `Student` model.
    *   `course_model.py`: Defines the `Course` model.
*   **`repository/`**: Contains the CRUD (Create, Read, Update, Delete) operations for interacting with the database.
    *   `stu_repo.py`: Handles database operations for students.
    *   `course_repo.py`: Handles database operations for courses.
*   **`services/`**: Implements the business logic and orchestrates interactions between routes and repositories.
    *   `stu_services.py`: Contains business logic related to student operations.
*   **`routes/`**: Defines the API endpoints for students and courses.
    *   `stu_routes.py`: FastAPI router for student-related endpoints.
    *   `course_routes.py`: FastAPI router for course-related endpoints.
*   **`exceptions/`**: Custom exception classes for handling specific error scenarios.
    *   `stu_duplicate_excep.py`: Exception for duplicate student entries.
    *   `stu_not_found.py`: Exception for when a student is not found.
*   **`pyproject.toml`**: Project configuration and dependency management.
*   **`test.py`**: Contains unit or integration tests for the application.

## Setup and Running

To set up and run this project locally, follow these steps:

### Prerequisites

*   Python 3.13+
*   PostgreSQL installed and running

### 1. Clone the repository

```bash
git clone https://github.com/talhabinhussain/fastapi_postgresql.git
cd pg-python
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
./.venv/Scripts/activate # On Windows
source .venv/bin/activate # On macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt # Assuming you have a requirements.txt, or use `pip install -e .` if pyproject.toml is configured for editable installs
```
*(Note: Based on `pyproject.toml`, you might need to generate `requirements.txt` first or install using `pip install .` after Poetry/PDM setup.)*
For this project, based on `pyproject.toml`, you would typically install dependencies using a tool like `pip` with the `install` command, but `pip install -e .` is more for editable installs, and `pip install -r requirements.txt` assumes a `requirements.txt` exists. Given the `pyproject.toml`, a direct `pip install ".[standard]"` or similar might be more appropriate if using `pip` directly without `poetry` or `pdm`.

Let's use `pip install -r requirements.txt` and assume the user will create it if not present, or `pip install fastapi[standard] psycopg2 requests sqlalchemy sqlmodel` directly. For simplicity and broad compatibility in a README, mentioning `requirements.txt` is common. I will assume `requirements.txt` will be created from `pyproject.toml`.

### 4. Database Configuration

Create a `.env` file in the project root and add your PostgreSQL connection string:

```
DATABASE_URL="postgresql://user:password@host:port/database_name"
```
Example:
```
DATABASE_URL="postgresql://postgres:mysecretpassword@localhost:5432/fastapi_db"
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

The API documentation will be available at `http://127.0.0.1:8000/docs`.
