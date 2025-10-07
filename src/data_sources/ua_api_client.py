"""Client wrapper to interact with the Universidad de Alicante open data API."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict, Iterable, Optional

import requests

from src.config.loader import APIConfig


@dataclass
class UAAPIQuery:
    """Encapsulates the filters supported by the UA data platform."""

    resource: str
    start: Optional[datetime] = None
    end: Optional[datetime] = None
    limit: int = 1000
    extra_params: Optional[Dict[str, Any]] = None

    def to_params(self) -> Dict[str, Any]:
        params: Dict[str, Any] = {"resource_id": self.resource, "limit": self.limit}
        if self.start:
            params["start"] = self.start.isoformat()
        if self.end:
            params["end"] = self.end.isoformat()
        if self.extra_params:
            params.update(self.extra_params)
        return params


class UAAPIClient:
    """Simple HTTP client to download datasets and metadata.

    The implementation is intentionally light-weight so that it can be used in
    scripts, notebooks or orchestrated data pipelines. It can be swapped for
    Azure Data Factory or other enterprise-grade components as the project
    evolves.
    """

    def __init__(self, config: APIConfig) -> None:
        self._base_url = config.base_url.rstrip("/")
        self._headers = {"User-Agent": "ua-energy-study/1.0"}
        if config.api_key:
            self._headers["Authorization"] = config.api_key
        self._timeout = config.timeout_seconds

    def fetch(self, query: UAAPIQuery) -> Iterable[Dict[str, Any]]:
        """Yield the records returned by the API for the given query."""

        url = f"{self._base_url}/datastore_search"
        response = requests.get(url, headers=self._headers, params=query.to_params(), timeout=self._timeout)
        response.raise_for_status()
        payload = response.json()
        records = payload.get("result", {}).get("records", [])
        for row in records:
            yield row

    def fetch_metadata(self, resource: str) -> Dict[str, Any]:
        """Download the metadata for a given dataset resource identifier."""

        url = f"{self._base_url}/datastore_search"
        params = {"resource_id": resource, "limit": 0}
        response = requests.get(url, headers=self._headers, params=params, timeout=self._timeout)
        response.raise_for_status()
        payload = response.json()
        return payload.get("result", {})
