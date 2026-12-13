"""Seed initial service catalog data into MongoDB Atlas."""

import sys
from typing import Dict, List

from pymongo.errors import PyMongoError

from app.database import close_mongo_connection, connect_to_mongo, get_database

SERVICES: List[Dict[str, object]] = [
    {
        "service_id": "S001",
        "name": "General Service",
        "description": "Routine vehicle maintenance",
        "starting_price": 2500,
        "estimated_duration_minutes": 120,
        "is_active": True,
    },
    {
        "service_id": "S002",
        "name": "Oil Replacement",
        "description": "Engine oil replacement service",
        "starting_price": 1200,
        "estimated_duration_minutes": 45,
        "is_active": True,
    },
    {
        "service_id": "S003",
        "name": "AC Inspection",
        "description": "Vehicle air conditioning inspection",
        "starting_price": 800,
        "estimated_duration_minutes": 30,
        "is_active": True,
    },
    {
        "service_id": "S004",
        "name": "Brake Inspection",
        "description": "Vehicle braking system inspection",
        "starting_price": 600,
        "estimated_duration_minutes": 30,
        "is_active": True,
    },
    {
        "service_id": "S005",
        "name": "Vehicle Inspection",
        "description": "General vehicle condition inspection",
        "starting_price": 1500,
        "estimated_duration_minutes": 60,
        "is_active": True,
    },
]


def seed_services() -> None:
    """Create unique service_id index and upsert initial services without overwriting."""
    try:
        connected, error = connect_to_mongo()
        if not connected:
            raise RuntimeError(error or "Unable to connect to MongoDB Atlas.")

        db = get_database()
        if db is None:
            raise RuntimeError("MongoDB database handle is not initialized.")

        services_collection = db["services"]
        index_name = services_collection.create_index("service_id", unique=True)

        inserted_count = 0
        existing_count = 0
        for service in SERVICES:
            result = services_collection.update_one(
                {"service_id": service["service_id"]},
                {"$setOnInsert": service},
                upsert=True,
            )
            if result.upserted_id is not None:
                inserted_count += 1
            else:
                existing_count += 1

        total_count = services_collection.count_documents({})
        print(f"Connected to MongoDB database '{db.name}'.")
        print(f"Ensured unique index '{index_name}' on collection 'services'.")
        print(
            f"Seed summary: {inserted_count} inserted, "
            f"{existing_count} skipped (already existed), {total_count} total documents."
        )
    finally:
        close_mongo_connection()


if __name__ == "__main__":
    try:
        seed_services()
    except (RuntimeError, PyMongoError) as exc:
        print(f"Seed failed: {exc}", file=sys.stderr)
        sys.exit(1)
