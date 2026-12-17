# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import os
from typing import Any

import certifi
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.database import Database

load_dotenv()

DEFAULT_DB_NAME = "green_auto_lca"


class DatabaseUnavailableError(RuntimeError):
    """Raised when MongoDB is not configured or cannot be reached."""


class MongoManager:
    """Manages the MongoDB Atlas client lifecycle and collection access."""

    def __init__(self, uri: str | None = None, db_name: str | None = None) -> None:
        self._uri = uri if uri is not None else os.getenv("MONGODB_URI", "").strip()
        self._db_name = (
            db_name
            if db_name is not None
            else (os.getenv("MONGODB_DATABASE", DEFAULT_DB_NAME).strip() or DEFAULT_DB_NAME)
        )
        self._client: MongoClient | None = None

    @property
    def is_configured(self) -> bool:
        return bool(self._uri)

    def connect(self) -> Database:
        if not self._uri:
            raise DatabaseUnavailableError(
                "MONGODB_URI is not set. Configure MONGODB_URI in the environment or .env file."
            )
        if self._client is None:
            self._client = MongoClient(
                self._uri,
                tlsCAFile=certifi.where(),
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
            )
        return self._client[self._db_name]

    def get_database(self) -> Database:
        return self.connect()

    def get_collection(self, name: str) -> Collection:
        return self.get_database()[name]

    @property
    def materials(self) -> Collection:
        return self.get_collection("materials")

    @property
    def lca_records(self) -> Collection:
        return self.get_collection("lca_records")

    @property
    def import_history(self) -> Collection:
        return self.get_collection("import_history")

    def ping(self) -> dict[str, Any]:
        """Verify connectivity to MongoDB without exposing credentials."""
        try:
            db = self.connect()
            db.command("ping")
            return {"ok": True, "database": self._db_name}
        except DatabaseUnavailableError:
            raise
        except Exception as exc:
            raise DatabaseUnavailableError(
                f"Unable to reach MongoDB database '{self._db_name}': {type(exc).__name__}"
            ) from exc

    def close(self) -> None:
        if self._client is not None:
            self._client.close()
            self._client = None


db_manager = MongoManager()
