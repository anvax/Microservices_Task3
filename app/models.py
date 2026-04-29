from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class StudentGroupLink(SQLModel, table=True):
    student_id: Optional[int] = Field(default=None, foreign_key="student.id", primary_key=True)
    group_id: Optional[int] = Field(default=None, foreign_key="group.id", primary_key=True)


class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str

    groups: List["Group"] = Relationship(back_populates="students", link_model=StudentGroupLink)


class Group(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str

    students: List[Student] = Relationship(back_populates="groups", link_model=StudentGroupLink)