from fastapi import FastAPI
from app.api.routes.item import router as item_router
from app.db.session import init_db
from app.exceptions.http_error import InternalServerError
import logging
from contextlib import asynccontextmanager

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler — replaces on_event('startup') and on_event('shutdown')
    """
    try:
        await init_db()
        logger.info("Database initialized successfully.")
    except Exception as e:
        logger.exception("Database initialization failed.")
        raise InternalServerError("Database connection failed. Please check MongoDB server.")

    yield

    logger.info("Application shutdown complete.")


app = FastAPI(
    title="FastAPI CRUD Microservice",
    lifespan=lifespan
)

app.include_router(item_router)


@app.get("/")
async def root():
    return {"message": "FastAPI CRUD Microservice is running successfully."}
