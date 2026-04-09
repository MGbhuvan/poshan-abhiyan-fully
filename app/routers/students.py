from fastapi import APIRouter, Response, status
from app.services.students_service import list_students, create_student, delete_student

router = APIRouter(prefix="/students", tags=["students"])


@router.get("")
def get_students():
    return list_students()


@router.post("", status_code=status.HTTP_201_CREATED)
def post_student(payload: dict):
    return create_student(payload)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_student(student_id: str):
    delete_student(student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
