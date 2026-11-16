"""Thin read-only client for the AVEVA PI Web API."""

from __future__ import annotations

import os
from typing import Any

import httpx


class PIConfigError(RuntimeError):
    """Raised when required configuration is missing."""


class PIClient:
    """Wrapper around the PI Web API. Only GET requests are issued."""

    def __init__(
        self,
        base_url: str,
        username: str | None = None,
        password: str | None = None,
        verify_ssl: bool = True,
        timeout: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        auth = (username, password) if username and password else None
        self._http = httpx.Client(
            base_url=base_url.rstrip("/") + "/",
            auth=auth,
            verify=verify_ssl,
            timeout=timeout,
            transport=transport,
            headers={"Accept": "application/json"},
        )

    @classmethod
    def from_env(cls) -> "PIClient":
        base_url = os.environ.get("PI_WEB_API_URL")
        if not base_url:
            raise PIConfigError("PI_WEB_API_URL must be set, e.g. https://pi-server/piwebapi")
        verify = os.environ.get("PI_VERIFY_SSL", "true").lower() not in ("false", "0", "no")
        return cls(
            base_url=base_url,
            username=os.environ.get("PI_USERNAME"),
            password=os.environ.get("PI_PASSWORD"),
            verify_ssl=verify,
        )

    def close(self) -> None:
        self._http.close()

    def _get(self, path: str, **params: Any) -> Any:
        clean = {k: v for k, v in params.items() if v is not None}
        response = self._http.get(path.lstrip("/"), params=clean)
        response.raise_for_status()
        return response.json()

    # Data Archive

    def list_data_servers(self) -> list[dict[str, Any]]:
        return self._get("dataservers").get("Items", [])

    def get_point_by_path(self, path: str) -> dict[str, Any]:
        return self._get("points", path=path)

    def search_points(
        self, name_filter: str, data_server_web_id: str, max_count: int = 100
    ) -> list[dict[str, Any]]:
        return self._get(
            f"dataservers/{data_server_web_id}/points",
            nameFilter=name_filter,
            maxCount=max_count,
        ).get("Items", [])

    def get_point_value(self, web_id: str) -> dict[str, Any]:
        return self._get(f"points/{web_id}/value")

    def get_point_recorded(
        self, web_id: str, start_time: str, end_time: str, max_count: int = 100
    ) -> dict[str, Any]:
        return self._get(
            f"points/{web_id}/recorded",
            startTime=start_time,
            endTime=end_time,
            maxCount=max_count,
        )

    def get_point_summary(
        self, web_id: str, start_time: str, end_time: str, summary_type: str = "Average"
    ) -> dict[str, Any]:
        return self._get(
            f"points/{web_id}/summary",
            startTime=start_time,
            endTime=end_time,
            summaryType=summary_type,
        )

    # Asset Framework

    def list_asset_servers(self) -> list[dict[str, Any]]:
        return self._get("assetservers").get("Items", [])

    def list_asset_databases(self, asset_server_web_id: str) -> list[dict[str, Any]]:
        return self._get(f"assetservers/{asset_server_web_id}/assetdatabases").get("Items", [])

    def search_elements(
        self, database_web_id: str, name_filter: str | None = None
    ) -> list[dict[str, Any]]:
        return self._get(
            f"assetdatabases/{database_web_id}/elements",
            nameFilter=name_filter,
        ).get("Items", [])

    def get_element_by_path(self, path: str) -> dict[str, Any]:
        return self._get("elements", path=path)

    def get_element_attributes(self, element_web_id: str) -> list[dict[str, Any]]:
        return self._get(f"elements/{element_web_id}/attributes").get("Items", [])

    def get_attribute_value(self, attribute_web_id: str) -> dict[str, Any]:
        return self._get(f"attributes/{attribute_web_id}/value")
