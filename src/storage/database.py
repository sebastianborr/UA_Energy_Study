"""Database utilities to persist raw and engineered features."""
from __future__ import annotations

from typing import Iterable, Sequence

import sqlalchemy
from sqlalchemy.engine import Engine

from src.config.loader import DatabaseConfig


class DatabaseWriter:
    """Helper that persists records into an analytical database."""

    def __init__(self, config: DatabaseConfig) -> None:
        self._engine = self._create_engine(config)

    @staticmethod
    def _create_engine(config: DatabaseConfig) -> Engine:
        url = sqlalchemy.engine.URL.create(
            drivername=config.driver,
            username=config.username,
            password=config.password,
            host=config.host,
            port=config.port,
            database=config.database,
        )
        return sqlalchemy.create_engine(url, pool_pre_ping=True)

    def write(self, table_name: str, rows: Iterable[dict]) -> int:
        """Bulk insert rows into the target table.

        Parameters
        ----------
        table_name:
            Name of the destination table. It typically matches the resource ID
            when ingesting from the UA API.
        rows:
            Iterable of dictionary-like records.
        """

        buffer = list(rows)
        if not buffer:
            return 0

        with self._engine.begin() as connection:
            connection.execute(sqlalchemy.text(self._build_insert_sql(table_name, buffer[0].keys())), buffer)
        return len(buffer)

    @staticmethod
    def _build_insert_sql(table_name: str, columns: Sequence[str]) -> str:
        placeholders = ", ".join(f":{column}" for column in columns)
        quoted_columns = ", ".join(f'"{column}"' for column in columns)
        return f"INSERT INTO {table_name} ({quoted_columns}) VALUES ({placeholders})"
