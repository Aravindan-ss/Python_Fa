from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings
from app.models.item import Item

client: AsyncIOMotorClient | None = None

async def init_db():
    global client
    client = AsyncIOMotorClient(settings.DATABASE_URL)
    await init_beanie(
        database=client.get_default_database(),
        document_models=[Item]
    )

def get_db_client() -> AsyncIOMotorClient:
    if client is None:
        raise RuntimeError("Database client not initialized. Call init_db first.")
    return client
