"""Utilities for loading and validating project configuration files.

The project is expected to keep configuration under the ``config`` directory.
This module exposes convenience functions to read YAML files, merge them with
environment overrides and return strongly typed objects ready to be consumed by
pipelines and experiments.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

import yaml


@dataclass
class DatabaseConfig:
    """Connection details for the analytical database used to store features."""

    driver: str
    host: str
    port: int
    database: str
    username: str
    password: str


@dataclass
class APIConfig:
    """Configuration required to interact with the UA open data platform."""

    base_url: str
    api_key: Optional[str] = None
    timeout_seconds: int = 30


@dataclass
class Settings:
    """Top level configuration entry point for the project."""

    api: APIConfig
    database: DatabaseConfig
    telemetry_connection_string: Optional[str] = None


class SettingsLoader:
    """Load project settings from YAML files.

    The loader centralises the I/O so that command line utilities, notebooks and
    production jobs can all build their configuration in a consistent manner.
    """

    def __init__(self, project_root: Path | None = None) -> None:
        self.project_root = project_root or Path(__file__).resolve().parents[2]

    def load(self, file_name: str = "settings.yaml") -> Settings:
        """Return a :class:`Settings` object populated from ``config/<file_name>``.

        Parameters
        ----------
        file_name:
            Name of the YAML file relative to the ``config`` directory. Defaults
            to ``settings.yaml``. ``settings.example.yaml`` can be copied and
            adapted for local development environments.
        """

        config_dir = self.project_root / "config"
        yaml_path = config_dir / file_name
        if not yaml_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {yaml_path}")

        data = self._load_yaml(yaml_path)
        return self._build_settings(data)

    @staticmethod
    def _load_yaml(path: Path) -> Dict[str, Any]:
        with path.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle)

    @staticmethod
    def _build_settings(data: Dict[str, Any]) -> Settings:
        api_section = data.get("api", {})
        db_section = data.get("database", {})
        telemetry_cs = data.get("telemetry_connection_string")

        api_config = APIConfig(
            base_url=api_section["base_url"],
            api_key=api_section.get("api_key"),
            timeout_seconds=api_section.get("timeout_seconds", 30),
        )
        db_config = DatabaseConfig(
            driver=db_section["driver"],
            host=db_section["host"],
            port=int(db_section.get("port", 0)),
            database=db_section["database"],
            username=db_section["username"],
            password=db_section["password"],
        )

        return Settings(api=api_config, database=db_config, telemetry_connection_string=telemetry_cs)


def get_settings(file_name: str = "settings.yaml", project_root: Path | None = None) -> Settings:
    """Helper that mirrors :meth:`SettingsLoader.load` for convenience."""

    loader = SettingsLoader(project_root=project_root)
    return loader.load(file_name=file_name)
