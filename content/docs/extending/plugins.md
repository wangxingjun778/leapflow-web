---
title: Write a Tool Plugin
weight: 1
---

A tool plugin adds agent-callable operations through a declared interface. It describes what each tool accepts, what it returns, and which effects it may produce. The runtime supplies discovery, approval, execution policy, and lifecycle management.

Use a tool plugin for an action or query. Use a [signal source](../signals-and-gateways/) for a long-running observation stream, or a [hardware extension](../hardware/) for device access.

## Define the contract

The following interface sketch summarizes the tool-plugin contract; it is not a complete installation example:

```python
@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str
    category: str
    tools: list[ToolMetadata]
    dependencies: list[str]

    def bind_runtime(self, **deps) -> None: ...
```

Choose a unique `plugin_id` and a category consistent with the tools' declared metadata. Declare required runtime dependencies and accept additional keyword arguments without assuming they are present.

## Describe each tool

| Field | Purpose |
|---|---|
| `name`, `description` | Identify the operation and explain its task relevance |
| `parameters_schema` | Validate inputs through JSON Schema |
| `handler` | Perform the declared operation |
| `mutates_state` | Declare whether the operation changes state |
| `execution_policy` | Specify execution and failure behavior within a batch |
| `x_leapflow.category` | Group the capability for discovery and context selection |
| `x_leapflow.risk_level` | Declare the operation's risk |
| `x_leapflow.disclosure` | Select bootstrap or on-demand disclosure; the default is on demand |

Describe input bounds and side effects explicitly. A tool that sends data to a remote service must account for disclosure consent as well as action approval.

## Install and inspect

Profile installation uses the documented plugin command or `plugin_install` tool, with a local package or marketplace source. New candidates begin at `DRAFT` and undergo the applicable validation and sandbox policy before use.

Inspect the active catalog:

```text
/plugin
/tool
```

Registration and callable availability are distinct under demand-driven admission. Discovery can disclose the exact schema for the current turn; execution still passes through normal policy and trust checks.

## Handle failures and resources

Return structured failure information with the source, category, recoverability, and known side effects. Distinguish an unavailable provider from a software defect. Preserve enough information to determine whether a mutating operation completed before a retry.

Declare resource ownership and release subscriptions, tasks, and connections on disable or unload. Keep vendor dependencies within the adapter that owns them. A background observer belongs in a lifecycle-managed source, not inside a short-lived tool call.

## Validate a bounded workflow

1. Inspect schema and dependency discovery.
2. Run a read-only or synthetic input case where appropriate.
3. Exercise invalid inputs, timeouts, cancellation, and cleanup.
4. Review a supervised mutation within a narrow scope.
5. Verify the actual outcome and retain unresolved effects explicitly.

See [Lifecycle and Trust](../lifecycle/) for state transitions and [Validation and Change Management](../../reference/development/) for rollout checks.
