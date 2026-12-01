---
title: Gateways, Apps, and MCP
weight: 8
---

These integration surfaces have different responsibilities. A gateway conversation is not the same as an app action pack, and an MCP tool is not automatically a trusted read.

## Gateway conversations

Gateway core owns lifecycle, routing, session isolation, approval, audit, and memory integration. Adapters own vendor authentication and sending semantics; normalizers translate platform schemas.

The source includes adapters for Feishu, DingTalk, Telegram, webhooks, and an API server. Actual use depends on credentials, installed platform dependencies, manifest configuration, and connection health. Do not treat every active signal-source integration as a fully configured gateway adapter.

```text
/gateway
```

Inbound events become typed `BackendEvent` data, are normalized/classified, and pass privacy/safety boundaries. Messages and callbacks may activate a decision. Lifecycle/record-only events do not trigger an LLM by default. Self-messages, duplicates, and blocked scopes must be explicitly handled.

Outbound sends are external effects: after a timeout, a message may already have been delivered. Verify delivery before repeating it.

## App Connector

```text
/app list
/app status PLATFORM
/app actions PLATFORM
/app events status PLATFORM
```

The setup guide and live action domains are the source of supported platform options. `/app connect PLATFORM` creates a connection through the normal approval path; `/app disconnect PLATFORM` retains configuration; `/app remove PLATFORM` removes it. Do not place vendor tokens or auth commands into generic gateway-core code.

One-shot `ExecutionBackend`/`CliBackend` actions and long-lived `BackendEventSource` subscribers are separate. A CLI NDJSON event consumer belongs to the observation lifecycle, not to a blocking one-shot action invocation.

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

This documents LeapFlow as an MCP **client**. It does not invent a standalone `leap mcp serve` command or a public REST/Python SDK copied from the site template.

## Private boundaries

Preserve profile/workspace/session identity across all inbound routes. Sensitive RECORD observations use private scoped admission and are not broadcast into shared memory. Vendor SDKs, scope names, console URLs, resource formats, and recovery playbooks remain in their platform/app package.

{{< source "src/leapflow/gateway/adapters" "src/leapflow/gateway/event_bridge.py" "src/leapflow/gateway/connectors" "src/leapflow/config.py" >}}
