from fastapi import FastAPI
from app.database import Base, engine
from app.loggers import setup_logger
from app.models import *
from api import task, users, auth
from app import middleware
from app.response_handlers import register_exception_handlers
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("App get started")
    app.state.name = "Anand"
    yield
    print("App get shutdown")


app = FastAPI(lifespan=lifespan)
Base.metadata.create_all(bind=engine)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(task.router)

app.middleware("http")(middleware.api_time_middleware)
register_exception_handlers(app)

loggers = setup_logger()


@app.get("/")
async def read_root():
    print(app.state.__dict__)
    loggers.info("Health Check Api Called")
    return {"Hello": "World"}

