from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional


class Genre(BaseModel):
    id: UUID
    name: str


class Person(BaseModel):
    id: UUID
    name: str
    role: str


class Film(BaseModel):
    id: UUID
    title: str
    description: Optional[str]
    imdb_rating: Optional[float]
    genres: List[Genre]
    persons: List[Person]
