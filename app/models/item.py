from beanie import Document
from uuid import UUID, uuid4
from typing import Optional

class Item(Document):
    id: UUID = uuid4()
    name: str
    price: float
    description: Optional[str] = None

    class Settings:
        name = "items"