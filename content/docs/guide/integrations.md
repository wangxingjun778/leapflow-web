---
title: Gateways, Apps, and MCP
weight: 8
---

These integration surfaces have different responsibilities. A gateway conversation is not the same as an app action pack, and an MCP tool is not automatically a trusted read.

## Gateway conversations

A gateway connects a platform conversation to a scoped LeapFlow session. Authentication, supported event types, and delivery behavior depend on the platform.

Gateway options include Feishu, DingTalk, Telegram, webhooks, and an API server. Inspect the installed options and connection status before use. Credentials, optional dependencies, and platform configuration are prerequisites; receiving events alone does not establish a working reply channel.

```text
/gateway
```

Inbound events are classified and checked against privacy and conversation scope. Messages and callbacks may start a task; lifecycle events and recording-only observations do not start a model turn by default. Self-messages, duplicates, and blocked scopes are excluded from actionable input.

Outbound sends are external effects: after a timeout, a message may already have been delivered. Verify delivery before repeating it.

## App Connector

```text
/app list
/app status PLATFORM
/app actions PLATFORM
/app events status PLATFORM
```

Use the connection's setup guide and live action listing to select supported operations. `/app connect PLATFORM` creates a connection through the approval path; `/app disconnect PLATFORM` retains configuration; `/app remove PLATFORM` removes it.

Action availability and event-subscription health are separate checks. A successful action does not demonstrate that the connection is receiving ongoing events.

## MCP client tools

LeapFlow can discover and invoke tools from configured external MCP servers. The protocol's schema is not proof of safety. Unannotated tools are treated conservatively under the default `mutating_only` approval policy; read-only annotations affect assessment, not universal trust.

Inspect the installed MCP configuration fields and live tools:

```bash
leap config list mcp
```

```text
/tool
/doctor
```

An MCP connection failure is distinct from a CuaDriver failure. Diagnose the relevant server command/endpoint, authentication, lifecycle, and tool schema. Avoid assuming `leap host doctor` checks every external MCP integration.

This guide covers LeapFlow as an MCP client. Use your server's documentation for its launch command, authentication, and deployment requirements.

## Private boundaries

Check which account, conversation, workspace, and session a connection can access. Sensitive recording evidence remains privately scoped rather than entering shared memory. Redact credentials and user content before exporting connection diagnostics.
