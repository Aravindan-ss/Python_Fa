from fastapi import APIRouter, status
from app.schemas.item import  ItemCreate, ItemUpdate
from app.services.item import create_item, get_items, get_item, update_item, delete_item
from pydantic import BaseModel

router = APIRouter(
    prefix="/api/v1/items",
    tags=["Items"],
)

class ResponseModel(BaseModel):
    status: str
    message: str
    data: list | dict | None


@router.post("/", response_model=ResponseModel, status_code=status.HTTP_201_CREATED)
async def create_item_endpoint(item: ItemCreate):
    new_item = await create_item(item)
    return ResponseModel(
        status="success",
        message="Item created successfully",
        data=new_item
    )


@router.get("/", response_model=ResponseModel)
async def read_items_endpoint(skip: int = 0, limit: int = 100):
    items = await get_items(skip, limit)
    return ResponseModel(
        status="success",
        message=f"Fetched {len(items)} items",
        data=items
    )


@router.get("/{item_id}", response_model=ResponseModel)
async def read_item_endpoint(item_id: str):
    db_item = await get_item(item_id)
    return ResponseModel(
        status="success",
        message="Item fetched successfully",
        data=db_item
    )


@router.put("/{item_id}", response_model=ResponseModel)
async def update_item_endpoint(item_id: str, item: ItemUpdate):
    updated_item = await update_item(item_id, item)
    return ResponseModel(
        status="success",
        message="Item updated successfully",
        data=updated_item
    )


@router.delete("/{item_id}", response_model=ResponseModel)
async def delete_item_endpoint(item_id: str):
    await delete_item(item_id)
    return ResponseModel(
        status="success",
        message="Item deleted successfully",
        data=None
    )
