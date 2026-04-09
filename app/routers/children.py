from fastapi import APIRouter, Response, status
from app.services.children_service import list_children, create_child, delete_child

router = APIRouter(prefix="/children", tags=["children"])


@router.get("")
def get_children():
    return list_children()


@router.post("", status_code=status.HTTP_201_CREATED)
def post_child(payload: dict):
    return create_child(payload)


@router.delete("/{child_code}", status_code=status.HTTP_204_NO_CONTENT)
def remove_child(child_code: str):
    delete_child(child_code)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
