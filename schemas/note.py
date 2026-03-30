from enum import Enum

from pydantic import BaseModel, Field, field_validator


class Tag(str, Enum):
    work = "work"
    personal = "personal"


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    content: str = Field(min_length=1, max_length=500)

    tag: Tag | None = None

    @field_validator('title', 'content')
    @classmethod
    def strip_and_validator(cls, value) -> str:
        if not value.strip():
            raise ValueError("Строка не может быть пустой")

        return value.strip()


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str
    tag: Tag | None = None
