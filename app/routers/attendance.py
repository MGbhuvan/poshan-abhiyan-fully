from fastapi import APIRouter, Response, status
from app.services.attendance_service import (
    list_attendance,
    create_attendance,
    patch_attendance,
    delete_attendance,
)

router = APIRouter(prefix="/attendance", tags=["attendance"])


@router.get("")
def get_attendance():
    return list_attendance()


@router.post("", status_code=status.HTTP_201_CREATED)
def post_attendance(payload: dict):
    return create_attendance(payload)


@router.patch("/{entry_id}")
def patch_attendance_status(entry_id: str, payload: dict):
    return patch_attendance(entry_id, payload.get("status"))


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_attendance(entry_id: str):
    delete_attendance(entry_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
