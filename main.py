from contextlib import asynccontextmanager
import time
from fastapi import FastAPI, Response, Request

# from fastapi.responses import JSONResponse
from database.db import create_db_and_tables
from routes.stu_routes import router as stu_router
from routes.stu_routes import public_router as stu_public_router
from routes.course_routes import router as course_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(stu_router)
app.include_router(stu_public_router)
app.include_router(course_router)


# @app.middleware("http")
# async def test_middleware(request: Request, call_next) -> Response:
#     api_key = request.headers.get("X-API-KEY")

#     if api_key is None:
#         return JSONResponse(status_code=401, content={"detail": "API key is missing"})

#     if api_key != "123":
#         return JSONResponse(status_code=401, content={"detail": "API key is invalid"})

#     response: Response = await call_next(request)
#     response.headers["api_information"] = "Student system"
#     print(response.headers, "\n")

#     return response


# @app.middleware("http")
# async def test_middleware(request: Request, call_next) -> Response:

#     start_time = time.time()

#     responce: Response = await call_next(request)

#     process_time = time.time() - start_time

#     print(f" Path: {request.url.path} | Time:-> {process_time} ")

#     return responce


@app.get("/health")
def get_health():
    print("  => endpoint health is running ")
    return {"message": "Server is running"}
