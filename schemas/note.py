from enum import Enum

from pydantic import BaseModel, Field

class Tag(str, Enum):
    work = "work"
    personal = "personal"

class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1)
    content: str = Field(..., min_length=1)
    tag: Tag


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str
    tag: Tag