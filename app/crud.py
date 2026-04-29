from sqlmodel import Session, select
from app.models import Student, Group


def create_student(session: Session, name: str):
    student = Student(name=name)
    session.add(student)
    session.commit()
    session.refresh(student)
    return student


def create_group(session: Session, name: str):
    group = Group(name=name)
    session.add(group)
    session.commit()
    session.refresh(group)
    return group


def get_student(session: Session, student_id: int):
    return session.get(Student, student_id)


def get_group(session: Session, group_id: int):
    return session.get(Group, group_id)


def delete_student(session: Session, student_id: int):
    student = session.get(Student, student_id)
    if student:
        session.delete(student)
        session.commit()


def delete_group(session: Session, group_id: int):
    group = session.get(Group, group_id)
    if group:
        session.delete(group)
        session.commit()


def get_students(session: Session):
    return session.exec(select(Student)).all()


def get_groups(session: Session):
    return session.exec(select(Group)).all()


def add_student_to_group(session: Session, student_id: int, group_id: int):
    student = session.get(Student, student_id)
    group = session.get(Group, group_id)

    if student and group:
        group.students.append(student)
        session.commit()


def remove_student_from_group(session: Session, student_id: int, group_id: int):
    student = session.get(Student, student_id)
    group = session.get(Group, group_id)

    if student in group.students:
        group.students.remove(student)
        session.commit()


def transfer_student(session: Session, student_id: int, from_group: int, to_group: int):
    remove_student_from_group(session, student_id, from_group)
    add_student_to_group(session, student_id, to_group)