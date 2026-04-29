from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.db import get_session
from app import crud
from app.schemas import StudentCreate

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/")
def create_student(data: StudentCreate, session: Session = Depends(get_session)):
    return crud.create_student(session, data.name)


@router.get("/")
def get_students(session: Session = Depends(get_session)):
    return crud.get_students(session)


@router.get("/{student_id}")
def get_student(student_id: int, session: Session = Depends(get_session)):
    return crud.get_student(session, student_id)


@router.delete("/{student_id}")
def delete_student(student_id: int, session: Session = Depends(get_session)):
    crud.delete_student(session, student_id)
    return {"status": "deleted"}