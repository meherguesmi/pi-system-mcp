---
name: pi-data-archive-points
description: Expert guidance on PI Data Archive points (tags), their attributes, and point types, based on the official AVEVA PI SDK and Data Archive documentation. Use when interpreting point metadata, choosing between point types, or deciding whether a value is archived.
---

# PI Data Archive points

## Concepts

- A point (tag) is created for every data source the PI System tracks. Points and their attributes are stored in the point database of the PI Base Subsystem.
- The `PIPoint` object is the main access point for a point's data and configuration. Its `PointType` property gives the data type of the stored values.
- Point attributes are named properties on a point (for example units, description, or engineering limits). Read them by name. Do not assume a fixed set exists on every point.

Sources:
- https://docs.aveva.com/bundle/pi-server-s-da-admin/page/1020357.html
- https://docs.aveva.com/bundle/af-sdk/page/html/T_OSIsoft_AF_PI_PIPoint.htm

## Using point metadata with the MCP tools

- `get_point` returns the point's details (name, path, units, data type). Read `PointType` before interpreting a value. A digital or string point needs different handling than a float point.
- `get_point_by_path` resolves a point from its full path. Use it when a user gives an exact path.
- `search_points` resolves names with wildcards. Confirm the match by reading `get_point` before using the result.

## Expert checks

- A point whose values are all identical or sparse may be a digital, string, or compressed point, not a stuck sensor. Check `PointType` first.
- If `get_point_value` is current but `get_point_recorded` is empty, the point may not be archiving for that window. Verify with `get_point_end`.
- Keep the point's WebId and path together in your answer so the user can find it again in PI System Explorer.
