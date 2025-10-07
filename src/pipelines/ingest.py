"""High level orchestration logic to pull data into the analytical storage."""
from __future__ import annotations

from datetime import datetime
from typing import Iterable

from src.config.loader import Settings
from src.data_sources.ua_api_client import UAAPIClient, UAAPIQuery
from src.storage.database import DatabaseWriter


def run_ingestion(settings: Settings, resource_id: str, start: datetime | None = None, end: datetime | None = None) -> int:
    """Download records from the UA API and persist them into the database.

    Parameters
    ----------
    settings:
        Project configuration describing API and database access credentials.
    resource_id:
        Identifier of the dataset to download.
    start, end:
        Optional datetime range for incremental loads.

    Returns
    -------
    int
        Number of records successfully stored.
    """

    client = UAAPIClient(settings.api)
    writer = DatabaseWriter(settings.database)
    query = UAAPIQuery(resource=resource_id, start=start, end=end)

    records = client.fetch(query)
    return writer.write(resource_id, records)


def materialize_dataset(settings: Settings, resource_id: str, rows: Iterable[dict]) -> int:
    """Persist a collection of pre-computed rows into storage."""

    writer = DatabaseWriter(settings.database)
    return writer.write(resource_id, rows)
