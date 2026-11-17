---
name: pi-smt-admin
description: Expert guidance on PI System Management Tools (PI SMT) for Data Archive administration, from the official PI Server documentation. Use when a question concerns Data Archive security, authentication, archive management, backups, point building, or message logs, or when a user asks how to do something in PI SMT.
---

# PI System Management Tools (PI SMT)

## Concepts

- PI SMT is the GUI for Data Archive administration. It covers security settings, managing archives, building and configuring points, and viewing message logs.
- It gives quick access to the Data Archive, security, and performance monitoring tools. It can also create points, backups, and audits.
- PI SMT is used by PI System administrators, process engineers, plant operators, and others who maintain a Data Archive.
- The official docs say PI SMT behaves differently by Data Archive version. Check the version before following a procedure.

Sources:
- https://docs.aveva.com/bundle/pi-server-l-da-smt
- https://docs.aveva.com/bundle/pi-server-f-da-smt/page/1021263.html

## Creating points

- Points can be created in PI SMT, with PI Builder, or from the command line.
- piconfig creates a point with a `@table pipoint` block in `@mode create`. Columns include `Tag`, `pointtype`, `pointsource`, and `descriptor`. End the block with `@ends`.
- PowerShell can do the same with `Get-PIDataArchiveConnection`, then `New-PIPoint -PointName ... -PointType ... -PointSource`.
- After creating points, verify them in PI SMT or with the PI Builder query.

Source: https://docs.aveva.com/bundle/pi-server-s-da-admin/page/1509131.html

## Security

- Security settings can be made stricter in PI SMT. The docs recommend disabling the least secure authentication method, which is explicit PI user accounts on the Data Archive.
- Before disabling explicit logins on an upgraded server, check the security configuration. The official docs say an upgrade may need a security configuration step first.
- Authentication and security overview topics are in the PI Server Data Archive admin guide.

Source: https://docs.aveva.com/bundle/pi-server-f-da-smt/page/1021385.html

## Archive management

- Archive management covers scheduled backups, including changing the backup time and the backup directory.
- Backup logs and messages can be viewed in PI SMT. Check them first when a backup fails.
- Future archives, which store forecast data, need Data Archive 2015 or later.

Source: https://docs.aveva.com/bundle/pi-server-s-da-admin/page/1018976.html

## Using this with the MCP tools

- This MCP server does not run PI SMT or change security or archives. It is read-only.
- Tell users when a fix must be done in PI SMT, and give the topic name so they can find it.
- Use the server's read tools to check the state, such as a point's current value, before recommending a change.
