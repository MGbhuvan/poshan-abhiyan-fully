from fastapi import APIRouter, Response, status
from app.services.pregnant_women_service import (
    list_pregnant_women,
    create_pregnant_woman,
    update_pregnant_woman,
    delete_pregnant_woman,
)

router = APIRouter(prefix="/pregnant-women", tags=["pregnant-women"])


@router.get("")
def get_pregnant_women():
    return list_pregnant_women()


@router.post("", status_code=status.HTTP_201_CREATED)
def post_pregnant_woman(payload: dict):
    return create_pregnant_woman(payload)


@router.patch("/{pw_id}")
def patch_pregnant_woman(pw_id: str, payload: dict):
    return update_pregnant_woman(pw_id, payload)


@router.delete("/{pw_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_pregnant_woman(pw_id: str):
    delete_pregnant_woman(pw_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
