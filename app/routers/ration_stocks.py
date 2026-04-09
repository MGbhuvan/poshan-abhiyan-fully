from fastapi import APIRouter, Response, status
from app.services.ration_stocks_service import (
    list_ration_stocks,
    create_ration_stock,
    delete_ration_stock,
)

router = APIRouter(prefix="/ration-stocks", tags=["ration-stocks"])


@router.get("")
def get_ration_stocks():
    return list_ration_stocks()


@router.post("", status_code=status.HTTP_201_CREATED)
def post_ration_stock(payload: dict):
    return create_ration_stock(payload)


@router.delete("/{entry_code}", status_code=status.HTTP_204_NO_CONTENT)
def remove_ration_stock(entry_code: str):
    delete_ration_stock(entry_code)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
