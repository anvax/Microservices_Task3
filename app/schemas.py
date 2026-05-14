from typing import Optional
from sqlmodel import SQLModel


class StudentCreate(SQLModel):
    name: str


class GroupCreate(SQLModel):
    name: str