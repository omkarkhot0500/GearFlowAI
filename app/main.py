"""FastAPI entry point for AutoCare AI (Phase 1)."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import close_mongo_connection, connect_to_mongo, ping_database

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Initialize and close the MongoDB connection with the app lifecycle."""
    connected, error = connect_to_mongo()
    if connected:
        logger.info("Connected to MongoDB Atlas database '%s'.", settings.DATABASE_NAME)
    else:
        logger.warning("MongoDB Atlas unavailable at startup: %s", error)

    try:
        yield
    finally:
        close_mongo_connection()
        logger.info("MongoDB connection closed.")


app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)


@app.get("/")
def root():
    """Return a basic service status message."""
    return {"message": "AutoCare AI backend is running"}


@app.get("/health")
def health_check():
    """Verify MongoDB Atlas connectivity via ping."""
    connected, error = ping_database()
    if not connected:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "status": "unhealthy",
                "database": "disconnected",
                "detail": error or "MongoDB is unavailable.",
            },
        )

    return {
        "status": "healthy",
        "database": "connected",
    }
