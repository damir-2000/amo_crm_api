from typing import Annotated

from pydantic import BaseModel, Field


class Error(BaseModel):
    code: str
    path: str
    detail: str


class ValidationError(BaseModel):
    request_id: str
    errors: list[Error]


class Model(BaseModel):
    validation_errors: Annotated[
        list[ValidationError], Field(alias="validation-errors")
    ]
    title: str
    type: str
    status: int
