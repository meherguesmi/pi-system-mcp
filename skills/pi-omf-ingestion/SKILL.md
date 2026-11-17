---
name: pi-omf-ingestion
description: Expert reference for the Open Message Format (OMF) and how it ingests data into the PI System through PI Web API with OMF. Use when a user asks how data gets into PI from non-PI sources, or when diagnosing why OMF-fed data is missing. This server is read-only and does not send OMF messages.
---

# OMF ingestion

## Concepts

- OMF defines the message headers and bodies that compliant AVEVA products read. It does not depend on a transport. Any protocol that supports headers and a body can carry it, such as HTTPS, AMQP, or Kafka.
- PI Web API with OMF must be installed on the PI System for it to receive and ingest OMF messages.
- Any hardware, operating system, or language that can send HTTPS requests can produce OMF.

Sources:
- https://docs.aveva.com/bundle/omf/
- https://docs.aveva.com/bundle/omf-with-pi-web-api/page/1017380.html

## Diagnosing missing OMF data

- Check that PI Web API with OMF is installed and running. Without it, the PI System does not ingest OMF messages.
- If data is missing for one source only, check that its messages are being sent and accepted. Look for rejections in the producer's responses.
- Once data arrives, read it with the normal read tools (`get_point_value`, `get_point_recorded`). The MCP server does not need to know how it was ingested.

## Scope

- Message construction, schemas, and sending are outside this MCP server. Refer users to the OMF specification for those details.
