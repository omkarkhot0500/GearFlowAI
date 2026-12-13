"""MongoDB Atlas connection management using a single PyMongo client."""

from typing import Optional, Tuple

from pymongo import MongoClient
from pymongo.database import Database
from pymongo.errors import (
    ConfigurationError,
    OperationFailure,
    PyMongoError,
    ServerSelectionTimeoutError,
)

from app.config import settings

_client: Optional[MongoClient] = None
_database: Optional[Database] = None


def _format_pymongo_error(exc: PyMongoError) -> str:
    """Return a clear, credential-free description of a MongoDB error."""
    if isinstance(exc, OperationFailure):
        errmsg = (exc.details or {}).get("errmsg") if isinstance(exc.details, dict) else None
        if errmsg:
            return f"MongoDB authentication or permission error: {errmsg}"
        return "MongoDB authentication or permission error. Check Atlas user credentials and permissions."
    if isinstance(exc, ServerSelectionTimeoutError):
        return (
            "Timed out connecting to MongoDB Atlas. Check your network connection, "
            "Atlas cluster status, and IP access list."
        )
    if isinstance(exc, ConfigurationError):
        return "Invalid MongoDB configuration or URI format. Verify MONGODB_URL in .env."
    return "Unable to connect to MongoDB Atlas due to a database client error."


def connect_to_mongo() -> Tuple[bool, Optional[str]]:
    """Initialize the process-wide MongoClient and verify connectivity with ping."""
    global _client, _database

    if not settings.MONGODB_URL:
        return False, "MONGODB_URL is not set in the .env file."

    try:
        if _client is None:
            _client = MongoClient(settings.MONGODB_URL, serverSelectionTimeoutMS=5000)
        _client.admin.command("ping")
        _database = _client[settings.DATABASE_NAME]
        return True, None
    except PyMongoError as exc:
        return False, _format_pymongo_error(exc)


def ping_database() -> Tuple[bool, Optional[str]]:
    """Verify live MongoDB connectivity using the ping command."""
    if _client is None:
        return connect_to_mongo()

    try:
        _client.admin.command("ping")
        return True, None
    except PyMongoError as exc:
        return False, _format_pymongo_error(exc)


def get_database() -> Optional[Database]:
    """Return the configured MongoDB database instance if initialized."""
    return _database


def close_mongo_connection() -> None:
    """Close the shared MongoClient on application shutdown."""
    global _client, _database

    if _client is not None:
        _client.close()
        _client = None
        _database = None
