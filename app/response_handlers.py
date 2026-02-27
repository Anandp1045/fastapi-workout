from fastapi import Request, HTTPException, status, FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
import logging

from pydantic import BaseModel
from typing import Any

class ApiResponseModel(BaseModel):
    result: int
    data: Any | None
    error : str | dict | None = ''
    stactrace: str | None = ""

logger = logging.getLogger(__name__)


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    field_errors = {}

    for error in exc.errors():
        field_name = error["loc"][-1]
        message = error["msg"]
        field_errors.setdefault(field_name, []).append(message)

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "result": 0,
            "data": None,
            "errors": field_errors,
            "stackTrace": ""
        }
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "result": 0,
            "data": None,
            "error": exc.detail,
            "stackTrace": ""
        }
    )


async def unexpected_exception_handler(request: Request, exc: Exception):
    logger.exception("Unexpected error", exc_info=exc)

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "result": -1,
            "data": None,
            "error": "Internal Server Error",
            "stackTrace": ""
        }
    )

def register_exception_handlers(app: FastAPI):
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(Exception, unexpected_exception_handler)

def success_response(data=None, status_code=200):
    return JSONResponse(
        status_code=status_code,
        content={
            "result": 1,
            "data": jsonable_encoder(data),
            "error": None,
            "stackTrace": ""
        }
    )