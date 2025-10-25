from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class ItemBase(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class Item(ItemBase):
    id: UUID

    class Config:
        orm_mode = True