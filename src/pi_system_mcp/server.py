"""MCP server exposing read-only AVEVA PI System operations."""

from __future__ import annotations

import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from .client import PIClient

mcp = FastMCP("pi-system")

_client: PIClient | None = None
MAX_BULK = 100


def get_client() -> PIClient:
    global _client
    if _client is None:
        _client = PIClient.from_env()
    return _client


def _json(data: Any) -> str:
    return json.dumps(data, indent=2, default=str)


@mcp.tool()
def list_data_servers() -> str:
    """List PI Data Archive servers visible to the PI Web API."""
    return _json(get_client().list_data_servers())


@mcp.tool()
def get_point_by_path(path: str) -> str:
    """Get a PI point by its full path, e.g. \\\\PISERVER\\SINUSOID."""
    return _json(get_client().get_point_by_path(path))


@mcp.tool()
def search_points(name_filter: str, data_server_web_id: str, max_count: int = 100) -> str:
    """Search PI points on a data server by name. Wildcards (*, ?) are allowed.

    Use list_data_servers first to obtain data_server_web_id.
    """
    return _json(get_client().search_points(name_filter, data_server_web_id, max_count))


@mcp.tool()
def get_point_value(web_id: str) -> str:
    """Get the current snapshot value of a PI point."""
    return _json(get_client().get_point_value(web_id))


@mcp.tool()
def get_point_recorded(
    web_id: str, start_time: str, end_time: str, max_count: int = 100
) -> str:
    """Get archived values for a PI point between two times.

    Times accept PI time syntax, e.g. '*-1d', 'Monday', or ISO 8601 timestamps.
    """
    return _json(get_client().get_point_recorded(web_id, start_time, end_time, max_count))


@mcp.tool()
def get_point_summary(
    web_id: str,
    start_time: str,
    end_time: str,
    summary_type: str = "Average",
    summary_duration: str = "",
) -> str:
    """Get a statistical summary for a PI point over a time range.

    summary_type examples: Average, Minimum, Maximum, Total, Count, StdDev, Range.
    Set summary_duration (e.g. '1h') to get one summary per interval.
    """
    return _json(
        get_client().get_point_summary(
            web_id, start_time, end_time, summary_type, summary_duration or None
        )
    )


@mcp.tool()
def list_asset_servers() -> str:
    """List PI Asset Framework (AF) servers."""
    return _json(get_client().list_asset_servers())


@mcp.tool()
def list_asset_databases(asset_server_web_id: str) -> str:
    """List AF databases on an AF server."""
    return _json(get_client().list_asset_databases(asset_server_web_id))


@mcp.tool()
def search_elements(database_web_id: str, name_filter: str = "") -> str:
    """Search AF elements in a database by name. Wildcards (*, ?) are allowed."""
    return _json(get_client().search_elements(database_web_id, name_filter or None))


@mcp.tool()
def get_element_by_path(path: str) -> str:
    """Get an AF element by full path, e.g. \\\\AFSERVER\\DB\\Plant1\\Unit1."""
    return _json(get_client().get_element_by_path(path))


@mcp.tool()
def get_element_attributes(element_web_id: str) -> str:
    """List the attributes of an AF element, including their WebIds."""
    return _json(get_client().get_element_attributes(element_web_id))


@mcp.tool()
def get_attribute_value(attribute_web_id: str) -> str:
    """Get the current value of an AF attribute."""
    return _json(get_client().get_attribute_value(attribute_web_id))


@mcp.tool()
def list_child_elements(element_web_id: str) -> str:
    """List the child elements of an AF element."""
    return _json(get_client().list_child_elements(element_web_id))


@mcp.tool()
def search_attributes(
    element_web_id: str, name_filter: str, search_full_hierarchy: bool = False
) -> str:
    """Search attributes by name under an AF element.

    Set search_full_hierarchy to include attributes of all descendant elements.
    """
    return _json(
        get_client().search_attributes(element_web_id, name_filter, search_full_hierarchy)
    )


@mcp.tool()
def search_event_frames(
    database_web_id: str,
    start_time: str,
    end_time: str,
    name_filter: str = "",
    template_name: str = "",
    max_count: int = 100,
) -> str:
    """Find AF event frames in a database between two times, optionally by name or template."""
    return _json(
        get_client().search_event_frames(
            database_web_id,
            start_time,
            end_time,
            name_filter or None,
            template_name or None,
            max_count,
        )
    )


@mcp.tool()
def list_element_templates(database_web_id: str) -> str:
    """List element templates in an AF database."""
    return _json(get_client().list_element_templates(database_web_id))


@mcp.tool()
def list_element_categories(database_web_id: str) -> str:
    """List element categories in an AF database."""
    return _json(get_client().list_element_categories(database_web_id))


@mcp.tool()
def get_point(web_id: str) -> str:
    """Get PI point details (name, path, units, data type) by WebId."""
    return _json(get_client().get_point(web_id))


@mcp.tool()
def get_point_end(web_id: str) -> str:
    """Get the most recent archived value of a PI point."""
    return _json(get_client().get_point_end(web_id))


@mcp.tool()
def get_point_values(web_ids: list[str]) -> str:
    """Get current snapshot values for several PI points in one call (max 100 WebIds)."""
    if len(web_ids) > MAX_BULK:
        raise ValueError(f"at most {MAX_BULK} WebIds per call")
    client = get_client()
    return _json({web_id: client.get_point_value(web_id) for web_id in web_ids})


@mcp.tool()
def get_stream_interpolated(
    web_id: str, start_time: str, end_time: str, interval: str = "1h"
) -> str:
    """Get interpolated values on a regular time grid for a point or AF attribute WebId."""
    return _json(get_client().get_stream_interpolated(web_id, start_time, end_time, interval))


@mcp.tool()
def get_stream_interpolated_at_times(web_id: str, times: list[str]) -> str:
    """Get interpolated values at specific timestamps for a point or AF attribute WebId."""
    return _json(get_client().get_stream_interpolated_at_times(web_id, times[:MAX_BULK]))


@mcp.tool()
def get_stream_plot(web_id: str, start_time: str, end_time: str, intervals: int = 24) -> str:
    """Get decimated values that preserve peaks, for trending a point or AF attribute."""
    return _json(get_client().get_stream_plot(web_id, start_time, end_time, intervals))


@mcp.tool()
def get_stream_recorded(
    web_id: str, start_time: str, end_time: str, max_count: int = 100
) -> str:
    """Get archived values for a point or AF attribute WebId between two times."""
    return _json(get_client().get_stream_recorded(web_id, start_time, end_time, max_count))


@mcp.tool()
def get_stream_summary(
    web_id: str,
    start_time: str,
    end_time: str,
    summary_type: str = "Average",
    summary_duration: str = "",
) -> str:
    """Get a summary for a point or AF attribute WebId. summary_duration gives per-interval results."""
    return _json(
        get_client().get_stream_summary(
            web_id, start_time, end_time, summary_type, summary_duration or None
        )
    )


@mcp.tool()
def get_attribute_by_path(path: str) -> str:
    """Get an AF attribute by path, e.g. \\\\AFSERVER\\DB\\Plant\\Unit1|Temperature."""
    return _json(get_client().get_attribute_by_path(path))


@mcp.tool()
def get_element(web_id: str) -> str:
    """Get an AF element by WebId, including its template and category."""
    return _json(get_client().get_element(web_id))


@mcp.tool()
def get_system_status() -> str:
    """Get PI Web API system status, if the server allows it."""
    return _json(get_client().get_system_status())


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
