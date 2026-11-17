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
        auth_mode: str = "basic",
        username: str | None = None,
        password: str | None = None,
        bearer_token: str | None = None,
        verify_ssl: bool | str = True,
        timeout: float = 30.0,
        max_count: int = 1000,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.max_count = max_count
        headers = {"Accept": "application/json"}
        auth: Any = None
        if auth_mode == "basic":
            if not (username and password):
                raise PIConfigError("basic auth requires PI_USERNAME and PI_PASSWORD")
            auth = (username, password)
        elif auth_mode == "bearer":
            if not bearer_token:
                raise PIConfigError("bearer auth requires PI_BEARER_TOKEN")
            headers["Authorization"] = f"Bearer {bearer_token}"
        elif auth_mode == "kerberos":
            try:
                from httpx_gssapi import OPTIONAL, GSSAPIAuth
            except ImportError as exc:
                raise PIConfigError(
                    'kerberos auth requires the extra: pip install "pi-system-mcp[kerberos]"'
                ) from exc
            auth = GSSAPIAuth(mutual_authentication=OPTIONAL)
        elif auth_mode != "anonymous":
            raise PIConfigError(f"unknown PI_AUTH_MODE: {auth_mode}")

        self._http = httpx.Client(
            base_url=base_url.rstrip("/") + "/",
            auth=auth,
            verify=verify_ssl,
            timeout=timeout,
            transport=transport,
            headers=headers,
        )

    @classmethod
    def from_env(cls) -> "PIClient":
        base_url = os.environ.get("PI_WEB_API_URL")
        if not base_url:
            raise PIConfigError("PI_WEB_API_URL must be set, e.g. https://pi-server/piwebapi")
        verify: bool | str = os.environ.get("PI_VERIFY_SSL", "true").lower() not in (
            "false",
            "0",
            "no",
        )
        ca_file = os.environ.get("PI_CA_FILE")
        if ca_file and verify:
            verify = ca_file
        username = os.environ.get("PI_USERNAME")
        password = os.environ.get("PI_PASSWORD")
        default_mode = "basic" if username or password else "anonymous"
        return cls(
            base_url=base_url,
            auth_mode=os.environ.get("PI_AUTH_MODE", default_mode).lower(),
            username=username,
            password=password,
            bearer_token=os.environ.get("PI_BEARER_TOKEN"),
            verify_ssl=verify,
            max_count=int(os.environ.get("PI_MAX_COUNT", "1000")),
        )

    def close(self) -> None:
        self._http.close()

    def _get(self, path: str, **params: Any) -> Any:
        clean = {k: v for k, v in params.items() if v is not None}
        for key in ("maxCount", "intervals"):
            if key in clean:
                clean[key] = max(1, min(int(clean[key]), self.max_count))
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
        self,
        web_id: str,
        start_time: str,
        end_time: str,
        summary_type: str = "Average",
        summary_duration: str | None = None,
    ) -> dict[str, Any]:
        return self._get(
            f"points/{web_id}/summary",
            startTime=start_time,
            endTime=end_time,
            summaryType=summary_type,
            summaryDuration=summary_duration,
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

    def list_child_elements(self, element_web_id: str) -> list[dict[str, Any]]:
        return self._get(f"elements/{element_web_id}/elements").get("Items", [])

    def search_attributes(
        self, element_web_id: str, name_filter: str, search_full_hierarchy: bool = False
    ) -> list[dict[str, Any]]:
        return self._get(
            f"elements/{element_web_id}/attributes",
            nameFilter=name_filter,
            searchFullHierarchy=str(search_full_hierarchy).lower(),
        ).get("Items", [])

    def search_event_frames(
        self,
        database_web_id: str,
        start_time: str,
        end_time: str,
        name_filter: str | None = None,
        template_name: str | None = None,
        max_count: int = 100,
    ) -> list[dict[str, Any]]:
        return self._get(
            f"assetdatabases/{database_web_id}/eventframes",
            startTime=start_time,
            endTime=end_time,
            nameFilter=name_filter,
            templateName=template_name,
            maxCount=max_count,
        ).get("Items", [])

    def list_element_templates(self, database_web_id: str) -> list[dict[str, Any]]:
        return self._get(f"assetdatabases/{database_web_id}/elementtemplates").get("Items", [])

    def list_element_categories(self, database_web_id: str) -> list[dict[str, Any]]:
        return self._get(f"assetdatabases/{database_web_id}/elementcategories").get("Items", [])

    def get_point(self, web_id: str) -> dict[str, Any]:
        return self._get(f"points/{web_id}")

    def get_point_end(self, web_id: str) -> dict[str, Any]:
        return self._get(f"streams/{web_id}/end")

    # Streams: work for both PI points and AF attributes

    def get_stream_interpolated(
        self, web_id: str, start_time: str, end_time: str, interval: str = "1h"
    ) -> dict[str, Any]:
        return self._get(
            f"streams/{web_id}/interpolated",
            startTime=start_time,
            endTime=end_time,
            interval=interval,
        )

    def get_stream_interpolated_at_times(self, web_id: str, times: list[str]) -> dict[str, Any]:
        return self._get(f"streams/{web_id}/interpolatedattimes", time=times)

    def get_stream_plot(
        self, web_id: str, start_time: str, end_time: str, intervals: int = 24
    ) -> dict[str, Any]:
        return self._get(
            f"streams/{web_id}/plot",
            startTime=start_time,
            endTime=end_time,
            intervals=intervals,
        )

    def get_stream_recorded(
        self, web_id: str, start_time: str, end_time: str, max_count: int = 100
    ) -> dict[str, Any]:
        return self._get(
            f"streams/{web_id}/recorded",
            startTime=start_time,
            endTime=end_time,
            maxCount=max_count,
        )

    def get_stream_summary(
        self,
        web_id: str,
        start_time: str,
        end_time: str,
        summary_type: str = "Average",
        summary_duration: str | None = None,
    ) -> dict[str, Any]:
        return self._get(
            f"streams/{web_id}/summary",
            startTime=start_time,
            endTime=end_time,
            summaryType=summary_type,
            summaryDuration=summary_duration,
        )

    # Other lookups

    def get_attribute_by_path(self, path: str) -> dict[str, Any]:
        return self._get("attributes", path=path)

    def get_element(self, web_id: str) -> dict[str, Any]:
        return self._get(f"elements/{web_id}")

    def get_system_status(self) -> dict[str, Any]:
        return self._get("system/status")
