from typing import List
from fastapi import HTTPException, status
from app.models.item import Item as ItemModel
from app.schemas.item import ItemCreate, ItemUpdate


async def create_item(item: ItemCreate) -> dict:
    db_item = ItemModel(**item.model_dump())
    await db_item.insert()
    return db_item.model_dump()


async def get_items(skip: int = 0, limit: int = 100) -> List[dict]:
    items = await ItemModel.find().skip(skip).limit(limit).to_list()
    return [item.model_dump() for item in items]


async def get_item(item_id: str) -> dict:
    item = await ItemModel.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID '{item_id}' not found"
        )
    return item.model_dump()


async def update_item(item_id: str, item: ItemUpdate) -> dict:
    db_item = await ItemModel.get(item_id)
    if not db_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID '{item_id}' not found"
        )
    await db_item.set(item.model_dump(exclude_unset=True))
    return db_item.model_dump()


async def delete_item(item_id: str) -> bool:
    db_item = await ItemModel.get(item_id)
    if not db_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with ID '{item_id}' not found"
        )
    await db_item.delete()
    return True
