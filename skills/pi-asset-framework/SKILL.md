---
name: pi-asset-framework
description: Navigate PI Asset Framework (AF) hierarchies with the pi-system MCP tools. Use when exploring plants, units, elements, attributes, templates, categories, or event frames such as batches and downtime.
---

# Asset Framework navigation

## Hierarchy walk

1. `list_asset_servers` returns AF servers.
2. `list_asset_databases(asset_server_web_id)` returns databases.
3. `search_elements(database_web_id, name_filter)` finds top-level elements. Omit the filter to list all.
4. `list_child_elements(element_web_id)` walks down the tree.
5. `get_element_attributes(element_web_id)` lists the attributes of one element.
6. `get_attribute_value(attribute_web_id)` reads an attribute's current value.

To jump directly to an element, use `get_element_by_path` with a path such as `\\AFSERVER\DB\Plant1\Unit1`.

## Finding attributes

- `search_attributes(element_web_id, name_filter, search_full_hierarchy=True)` searches an element and all of its descendants. Use it when the attribute could be on a child element.
- Attribute values are often linked to PI points. If `get_attribute_value` returns a point-backed value, you can read the history with the point tools.

## Event frames

- `search_event_frames(database_web_id, start_time, end_time, name_filter, template_name)` finds batches, downtime, alarms, and similar events.
- Use `template_name` to narrow results to one event type. Use `list_element_templates` or `list_element_categories` to find valid names.
- Use a time window from `pi-time-and-summaries`.

## Rules

- Resolve WebIds through the lookup tools. Do not guess them.
- Element names are case-sensitive in paths. Prefer search over hand-built paths when unsure.
- The server is read-only. Do not try to create or modify elements or templates.
