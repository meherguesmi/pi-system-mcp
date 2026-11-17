---
name: pi-analytics-notifications
description: Expert overview of PI Analysis Service, Asset Analytics, and PI Notifications from the official AVEVA docs. Use when a user asks why an analysis or alert did or did not fire, or how analyses and notification rules relate to AF elements and PI points.
---

# Analyses and notifications

## Concepts

- Analyses run on the PI Analysis Service. Analysis outputs are written back to the PI System, so they can be read like any other value.
- Asset Analytics gives insight into analysis and service performance. Its Management feature needs the Management plug-in in PI System Explorer.
- Notifications are rules that alert users to real-time conditions. Messages can be customized, sent by email to people or groups, or posted to a web service. Escalations are configured separately.
- If the Analysis Service uses claims, users signing in through PI System Explorer can use OpenID Connect (OIDC) to reach other claims-enabled PI resources.

Sources:
- https://docs.aveva.com/bundle/pi-server-f-af-analytics/page/1022570.html
- https://docs.aveva.com/bundle/pi-server-f-af-analytics/page/1022067.html

## Using this with the MCP tools

- To check an analysis output, find its target attribute or point with `search_attributes` or `search_points`, then read it with `get_attribute_value` or `get_point_recorded`.
- To check an alert condition's input, read the source point over the window in question with `get_point_recorded`.

## Expert checks

- An analysis that did not fire may have had no input in the window. Check the inputs before blaming the rule.
- Notification rules and analyses are configured in PI System Explorer. This server cannot change them, so describe the fix for the user to apply.
- Verify settings in the official docs for your PI version. Behaviour and plug-in availability vary by release.
