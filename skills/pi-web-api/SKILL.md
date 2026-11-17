---
name: pi-web-api
description: Navigate AVEVA PI System data through the PI Web API and the pi-system MCP tools. Use when finding PI points or data servers, reading current or archived values, or resolving WebIds.
---

# PI Web API navigation

## Core workflow

1. `list_data_servers` returns Data Archive servers. Each item has a `WebId`.
2. `search_points(name_filter, data_server_web_id)` finds points. Wildcards `*` and `?` are allowed.
3. Use the point's `WebId` for everything else: `get_point`, `get_point_value`, `get_point_recorded`, `get_point_summary`, `get_point_end`.
4. To look up a point you already know by path, use `get_point_by_path` with a path like `\\PISERVER\SINUSOID`.

## Rules

- Always resolve a `WebId` from a lookup tool. Never guess or construct one.
- List endpoints return `{"Items": [...]}`. The MCP tools unwrap this to a list.
- Use `get_point_values` for several points at once. Pass at most 100 WebIds per call.
- Use `maxCount` to limit archive reads. The default is 100.
- The server is read-only. Do not attempt to write values, create elements, or edit attributes.

## Choosing a value tool

- Current value only: `get_point_value`.
- Most recent archived value: `get_point_end`.
- Raw archived values over a range: `get_point_recorded`.
- Aggregated result over a range: `get_point_summary`.
- Current value of an AF attribute: `get_attribute_value` (requires the attribute WebId).
