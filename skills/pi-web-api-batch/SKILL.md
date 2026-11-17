---
name: pi-web-api-batch
description: Expert guidance on PI Web API batch requests, selectedFields, and webIdType, based on the official PI Web API reference. Use when reducing the number of HTTP calls, trimming large responses, or handling WebId formats. The pi-system MCP server is read-only, so batch POSTs are reference material here, not something this server can send.
---

# PI Web API batch, field selection, and WebId types

## Batch

- A batch request sends several logical REST requests in one HTTP POST to the batch endpoint.
- The body is a dictionary of named sub-requests. Each has a `Method` (GET, POST, PUT, or PATCH) and a `Resource` URL. POST sub-requests include a `Content` string.
- Sub-requests can depend on each other. A later request can read a value from an earlier response with a JSON path such as `$.1.Headers.Location`.
- A request can use a template in place of a resource. A single JSON path can select several tokens, and one sub-request is made per token.
- The response is a dictionary keyed by the same names. Each entry has a status, headers, and content.

Source: https://docs.aveva.com/bundle/pi-web-api/page/1023110.html

## selectedFields

- `selectedFields` limits a response to the fields you name, separated by semicolons (`;`).
- Use it on large list responses to cut bandwidth. The MCP tools do not set it today, so a list call returns every field.

Source: https://docs.aveva.com/bundle/pi-web-api-reference/page/help/topics/selected-fields.html

## webIdType

- `webIdType` sets the WebId format for a request. The default comes from the server's `WebIDType` configuration.
- Set it only when the server's default does not match the WebId you have.

Source: https://github.com/Zordiac/PI-Web-API-Client-DotNet-Standard/blob/master/docs/Api/AttributeApi.md (third-party client documentation of the same parameter; confirm against the official reference)

## Using this with the MCP server

- `get_point_values` already reduces round trips for current values, up to 100 WebIds per call. It issues one request per point, so it does not use the batch endpoint.
- Do not promise batch writes. The server is read-only.
