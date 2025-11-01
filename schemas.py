from pydantic import BaseModel, ConfigDict
from typing import Any, Optional

class BookBase(BaseModel):
    title: str
    author: str
    description: str
    year: str

class BookCreate(BookBase):
    pass

class BookGetResponse(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BookPostResponse(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BaseResponse(BaseModel):
    status: int
    message: str
    data: Optional[Any] = None
    error: Optional[Any] = None
    model_config = ConfigDict(from_attributes=True)
