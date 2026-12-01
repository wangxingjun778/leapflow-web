---
title: Write a Tool Plugin
weight: 1
---

A capability that can only exist by editing core is a design failure. LeapFlow ships every capability — tools, LLM backends, platform adapters, signal sources, vision processors, hardware transports — behind a `@runtime_checkable` Protocol, so the answer to a missing capability is a new implementation of an existing Protocol, not a special case in the engine.

## Extension Protocols

| Protocol | Module | Registers |
|---|---|---|
| `ToolPlugin` | `plugins/protocol.py` | Callable tools exposed to the LLM |
| `GatewayAdapterPlugin` | `gateway/adapter_registry.py` | An IM or platform adapter factory |
| `LLMProviderPlugin` | `llm/provider_registry.py` | An LLM API backend |
| `SelectionPolicyPlugin` | `plugins/selection_policy.py` | Choosing among admissible tool candidates |
| `SignalSource` | `perception/signal_source.py` | Stateless event → signal transform |
| `ActiveSignalSource` | `perception/active_signal_source.py` | Long-running signal emitter |
| `CVProcessor` | `perception/cv_processor.py` | Frame-pair visual diff |
| `HardwareContextProvider` | `hardware/providers/` | Device discovery and channel declaration |
| `HardwareTransport`, `FrameTransport` | `hardware/transport.py` | Device reads/writes; optional frame side protocol |
| `NodeSkill` | `hardware/skills/ports.py` | A node-local skill (plan → execute) |

## The ToolPlugin contract

```python
@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str        # unique key: registry, trust ledger, fiber id
    category: str         # PCD grouping; must match each tool's x_leapflow.category
    tools: list[ToolMetadata]
    dependencies: list[str]
    def bind_runtime(self, **deps) -> None: ...
```

`ToolMetadata` is the single source of truth per tool: `name`, `description`, `parameters_schema` (JSON Schema), `handler`, plus:

- `mutates_state` and `execution_policy` — what the tool changes and how a failure inside a batch is allowed to affect its siblings. These drive `SideEffectState`; no tool-name list does.
- `x_leapflow` — LeapFlow extensions such as `category`, `risk_level`, and `disclosure` (`bootstrap` or `on_demand`, default `on_demand`).

`bind_runtime` receives the dependencies the plugin declared. Ignore unknown keyword arguments so new injections do not break your plugin.

## Registration paths

| Source | How it arrives | Initial trust |
|---|---|---|
| Built-in | Listed in `plugins/tool_plugins/__init__.py` and adopted at boot | DRAFT in principle; exercised by the test suite |
| Profile install | `plugin_install` tool or `/plugin` command from a local directory or marketplace | DRAFT, sandboxed smoke and behaviour tests before publish |
| Entry point | `pip install` a package that exposes the relevant group | Depends on the group (see below) |

Entry-point groups that are discovered automatically: `leapflow.llm_providers`, `leapflow.gateway.adapters`, `leapflow.hardware.providers`, `leapflow.hardware.transports`, `leapflow.hardware.skills`.

## Keep the dependency direction

- `leapflow.plugins` owns contracts, discovery, lifecycle, isolation, and distribution. It never imports a tool module; `plugins/tool_plugins/` is the single layer allowed to wrap tool implementations (`tests/test_architecture_contracts.py` enforces this).
- Gateway core never imports a platform SDK. Vendor code — credentials, wire formats, error shapes — lives in `gateway/adapters/<platform>.py`, `normalizers/<platform>.py`, `validators/<platform>.py`, or that app's action pack.
- Hardware skills import only `protocol`, `ports`, `geometry`, and `digest` from LeapFlow.

## Failures are typed

Return failures as `FailureEnvelope` values with source, category, recoverability, and side-effect state. A bare string or ad hoc dict makes the recovery coordinator guess; a local defect (`AttributeError`, `TypeError`, `KeyError`, ...) is classified by type as `internal_defect` and freezes trust — so raise it rather than hide it, but never catch it and convert it to a provider error.

{{< source "src/leapflow/plugins/protocol.py" "src/leapflow/plugins/registry.py" "src/leapflow/plugins/selection_policy.py" "src/leapflow/gateway/adapter_registry.py" "src/leapflow/llm/provider_registry.py" "docs/plugins/third_party_plugin_development.md" >}}
