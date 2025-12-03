from typing import Literal

from pydantic import BaseModel
from datetime import datetime


class IdResponse(BaseModel):
    id: int


class SuccessResponse(BaseModel):
    status: Literal["success"]


class CreateAdRequest(BaseModel):
    title: str
    description: str
    price: float
    author: str


class CreateAdResponse(IdResponse):
    pass


class UpdateAdRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    price: float | None = None
    author: str | None = None


class UpdateAdResponse(IdResponse):
    pass


class GetAdResponse(BaseModel):
    id: int
    title: str
    description: str
    price: float
    author: str
    created_at: datetime


class SearchAdResponse(BaseModel):
    results: list[GetAdResponse]


class DeleteAdResponse(SuccessResponse):
    pass