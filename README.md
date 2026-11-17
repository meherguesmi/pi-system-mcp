# pi-system-mcp

Read-only [Model Context Protocol](https://modelcontextprotocol.io) server for AVEVA PI System, built on the PI Web API.

It exposes tools to browse PI Data Archive points, read current and historical values, and navigate Asset Framework (AF) elements and attributes. It issues GET requests only.

## Configuration

| Variable | Required | Description |
| --- | --- | --- |
| `PI_WEB_API_URL` | yes | Base URL, e.g. `https://pi-server/piwebapi` |
| `PI_AUTH_MODE` | no | `basic`, `bearer`, `kerberos`, or `anonymous`. Defaults to `basic` if credentials are set, otherwise `anonymous`. |
| `PI_USERNAME` / `PI_PASSWORD` | for `basic` | Basic auth credentials. |
| `PI_BEARER_TOKEN` | for `bearer` | Bearer token sent as `Authorization: Bearer ...`. |
| `PI_CA_FILE` | no | Path to a PEM CA bundle for servers that use a private CA. Ignored when `PI_VERIFY_SSL=false`. |
| `PI_MAX_COUNT` | no | Upper limit applied to `maxCount` and plot `intervals` on every request. Default `1000`. |
| `PI_VERIFY_SSL` | no | Set `false` only for test servers with self-signed certificates. Default `true`. |

Kerberos needs the optional extra and a valid ticket (`kinit`) on the host:

```bash
pip install -e ".[kerberos]"
```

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

All tools are read-only.

- Data Archive: `list_data_servers`, `get_point_by_path`, `get_point`, `search_points`, `get_point_value`, `get_point_values`, `get_point_end`, `get_point_recorded`, `get_point_summary`
- Streams (point or AF attribute WebIds): `get_stream_recorded`, `get_stream_interpolated`, `get_stream_interpolated_at_times`, `get_stream_plot`, `get_stream_summary`
- Asset Framework: `list_asset_servers`, `list_asset_databases`, `search_elements`, `get_element_by_path`, `list_child_elements`, `get_element_attributes`, `search_attributes`, `get_attribute_value`, `search_event_frames`, `list_element_templates`, `list_element_categories`, `get_element`, `get_attribute_by_path`
- Server: `get_system_status`

Typical flow: `list_data_servers` → `search_points` → `get_point_value` or `get_point_recorded` using the returned `WebId`.

## Running against a PI System on your laptop

- Use the PI Web API URL of the local install, for example `https://localhost/piwebapi`. A local install often has a self-signed certificate: set `PI_CA_FILE` to its exported PEM, or `PI_VERIFY_SSL=false` for local testing only.
- Use a dedicated PI identity with read-only access, such as a mapping to a read-only PI identity, rather than an administrator account. The server only sends GET requests, but PI security should enforce read-only too.
- Windows Kerberos or NTLM login is not supported on Windows by the optional `kerberos` extra, which needs GSSAPI. Use Basic or Bearer auth on a Windows laptop, or ask your PI administrator what PI Web API accepts.
- Keep credentials in environment variables or your MCP client's secret store. Do not commit them.
- Tool results are sent to the AI model you use. Check that your company allows that for your process data.

## Agent and skills

- `agents/pi-system-agent.md` is an agent prompt. It has a tool selection guide, investigation playbooks, and guardrails, and it keeps the server's read-only rule.
- `skills/*/SKILL.md` are guides for PI Web API, time strings, AF, templates, SMT, OMF, analytics, and troubleshooting.

Install the agent and skills in a client that loads them, such as Claude Code or GitHub Copilot. Then register the MCP server above. The skills are based on search snippets of the AVEVA docs, not the full pages, so check the cited pages before relying on them.

## Tests

```bash
pytest
```

Tests use mocked HTTP responses and do not require a PI server.
