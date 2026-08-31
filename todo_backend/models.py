from pydantic import BaseModel, Field
from typing import Optional

class TodoBase(BaseModel):
    title: str
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class TodoOut(TodoBase):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True