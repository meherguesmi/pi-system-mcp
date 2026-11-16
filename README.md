# pi-system-mcp

Read-only [Model Context Protocol](https://modelcontextprotocol.io) server for AVEVA PI System, built on the PI Web API.

It exposes tools to browse PI Data Archive points, read current and historical values, and navigate Asset Framework (AF) elements and attributes. It issues GET requests only.

## Configuration

| Variable | Required | Description |
| --- | --- | --- |
| `PI_WEB_API_URL` | yes | Base URL, e.g. `https://pi-server/piwebapi` |
| `PI_USERNAME` / `PI_PASSWORD` | no | Basic auth credentials. Omit to use the server's default auth. |
| `PI_VERIFY_SSL` | no | Set `false` only for test servers with self-signed certificates. Default `true`. |

## Install and run

```bash
pip install -e ".[dev]"
PI_WEB_API_URL=https://pi-server/piwebapi PI_USERNAME=... PI_PASSWORD=... pi-system-mcp
```

Example MCP client entry:

```json
{
  "mcpServers": {
    "pi-system": {
      "command": "pi-system-mcp",
      "env": {
        "PI_WEB_API_URL": "https://pi-server/piwebapi",
        "PI_USERNAME": "your-user",
        "PI_PASSWORD": "your-password"
      }
    }
  }
}
```

## Tools

- Data Archive: `list_data_servers`, `get_point_by_path`, `search_points`, `get_point_value`, `get_point_recorded`, `get_point_summary`
- Asset Framework: `list_asset_servers`, `list_asset_databases`, `search_elements`, `get_element_by_path`, `get_element_attributes`, `get_attribute_value`

Typical flow: `list_data_servers` → `search_points` → `get_point_value` or `get_point_recorded` using the returned `WebId`.

## Tests

```bash
pytest
```

Tests use mocked HTTP responses and do not require a PI server.
