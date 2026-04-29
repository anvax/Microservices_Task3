from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.db import get_session
from app import crud
from app.schemas import GroupCreate

router = APIRouter(prefix="/groups", tags=["Groups"])


@router.post("/")
def create_group(data: GroupCreate, session: Session = Depends(get_session)):
    return crud.create_group(session, data.name)


@router.get("/")
def get_groups(session: Session = Depends(get_session)):
    return crud.get_groups(session)


@router.get("/{group_id}")
def get_group(group_id: int, session: Session = Depends(get_session)):
    return crud.get_group(session, group_id)


@router.delete("/{group_id}")
def delete_group(group_id: int, session: Session = Depends(get_session)):
    crud.delete_group(session, group_id)
    return {"status": "deleted"}


@router.post("/{group_id}/add_student/{student_id}")
def add_student(group_id: int, student_id: int, session: Session = Depends(get_session)):
    crud.add_student_to_group(session, student_id, group_id)
    return {"status": "added"}


@router.post("/{group_id}/remove_student/{student_id}")
def remove_student(group_id: int, student_id: int, session: Session = Depends(get_session)):
    crud.remove_student_from_group(session, student_id, group_id)
    return {"status": "removed"}


@router.get("/{group_id}/students")
def get_students(group_id: int, session: Session = Depends(get_session)):
    group = crud.get_group(session, group_id)
    return group.students


@router.post("/transfer/")
def transfer(student_id: int, from_group: int, to_group: int, session: Session = Depends(get_session)):
    crud.transfer_student(session, student_id, from_group, to_group)
    return {"status": "transferred"}