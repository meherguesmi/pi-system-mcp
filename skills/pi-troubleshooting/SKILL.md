---
name: pi-troubleshooting
description: Diagnose errors and empty results from the pi-system MCP server and PI Web API, including authentication, SSL, WebId, and time-range problems. Use when a PI tool call fails or returns no data.
---

# PI troubleshooting

## Configuration errors (raised before any request)

- `PI_WEB_API_URL must be set`: set the base URL, for example `https://pi-server/piwebapi`.
- `basic auth requires PI_USERNAME and PI_PASSWORD`: set both, or change `PI_AUTH_MODE`.
- `bearer auth requires PI_BEARER_TOKEN`: set the token.
- `kerberos auth requires the extra`: install with `pip install -e ".[kerberos]"`.
- `unknown PI_AUTH_MODE`: use `basic`, `bearer`, `kerberos`, or `anonymous`.

## HTTP errors

- **401 Unauthorized**: credentials are wrong, expired, or the auth mode does not match the server. For Kerberos, check that a valid ticket exists (`klist`, then `kinit`).
- **403 Forbidden**: the account lacks read permission on that data server or AF database.
- **404 Not Found**: the WebId is stale or belongs to a different server. Re-run the lookup tool.
- **SSL certificate errors**: fix the trust chain first. Set `PI_VERIFY_SSL=false` only on a test server.
- **Connection errors**: check the host, port, and that the PI Web API service is running.

## Empty or unexpected results

- No archive values: confirm the time window with `get_point_end`, then widen it.
- Summary returns nothing: check that `summary_type` is valid and that the window has data.
- Search returns nothing: remove the name filter, or check wildcards. Filters are case-insensitive but must match the name.
- Wrong values: check the point's units and data type with `get_point`.

## Reporting

When a call fails, report the tool name, the HTTP status or error message, and the input that caused it. Do not include passwords or tokens in the report.
