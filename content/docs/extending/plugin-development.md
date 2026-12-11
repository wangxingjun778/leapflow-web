---
title: "Plugin Development Specification"
weight: 5
description: "Public contracts for tool metadata, runtime binding, discovery, governed execution, and model or evidence extensions."
---

A plugin supplies a bounded capability through an explicit contract. Its declaration, operational availability, and permission to act are separate. This specification defines the extension responsibilities; use [Write a Tool Plugin](../plugins/) for an integration workflow and [Plugin Lifecycle Specification](../plugin-lifecycle/) for state and management behavior.

## Extension contracts

| Responsibility | Contract | Discovery or composition |
|---|---|---|
| Agent-callable operations | `ToolPlugin` and `ToolMetadata` | Built-in package, profile files, marketplace, or explicit registration |
| Messaging platforms | `GatewayAdapterPlugin` and `PlatformAdapter` | `leapflow.gateway.adapters` or explicit registration |
| Primary inference | `LLMProviderPlugin` | `leapflow.llm_providers` |
| Eligible-tool selection | `SelectionPolicyPlugin` | `leapflow.selection_policies` |
| Stateless observations | `SignalSource` | Signal-source registry |
| Resource-owning observations | `ActiveSignalSource` | Active-source manager |
| Frame-pair processing | `CVProcessor` | Processor registry |
| Frame persistence | `FrameStore` | Explicit registration |
| Device declarations | `HardwareContextProvider` | `leapflow.hardware.providers` |
| Device operations and optional frames | `HardwareTransport`, `FrameTransport` | `leapflow.hardware.transports` |
| Node-local procedures | `NodeSkill` | `leapflow.hardware.skills` |

These extension points use runtime-checkable Protocols. The primary `LLMProvider` invocation base remains an ABC. `ToolPlugin` has no setuptools entry-point discovery group. Lifecycle ownership differs by subsystem; a shared interface style does not imply that every extension uses `PluginFiber`.

## Tool declaration

The public tool types are available from `leapflow.plugins.protocol`. The following sketch describes the interface rather than a complete implementation:

```python
from typing import Any, Protocol, runtime_checkable
from leapflow.plugins.protocol import ToolMetadata

@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str
    category: str
    tools: list[ToolMetadata]
    dependencies: list[str]

    def bind_runtime(self, **deps: Any) -> None: ...
```

IDs must be unique; duplicate registration is refused. Choose a category consistent with each tool's metadata. `ToolMetadata` owns both the handler and its provider-facing schema.

| Field | Contract |
|---|---|
| `name`, `description` | Stable operation identity and task-relevant explanation |
| `parameters_schema` | JSON Schema for supported arguments and bounds |
| `handler` | Callable implementing the declared operation |
| `x_leapflow` | Metadata dictionary; generated tools require `category` and `risk_level` |
| `mutates_state` | Explicit state-change declaration; default `False` |
| `execution_policy` | Execution and failure semantics; an omitted policy fails safe as external |

`to_openai_schema()` emits the function-calling schema and folds nonempty policy and mutation fields into `x_leapflow`. Do not maintain a second handwritten schema/handler catalog.

| Metadata | Values or responsibility |
|---|---|
| `category` | Discovery and PCD grouping |
| `risk_level` | `read_only`, `low`, `medium`, `high` |
| `disclosure` | `bootstrap` or `on_demand`; omitted means `on_demand` |
| `schema_cost` | `low`, `medium`, `high` token-cost hint |
| `requires_approval` | Applicable action-approval requirement |

Risk and schema size do not imply bootstrap disclosure. Validation rejects malformed metadata, invalid schemas, noncallable handlers, and mutations missing required approval/idempotency declarations.

### Execution policy

| Policy | Meaning after failure |
|---|---|
| `read_only` | No declared mutation; preserve failure classification |
| `mutating_idempotent` | Reapplication converges; recovery still follows the owning policy |
| `mutating_once` | A one-shot effect may have landed; verify before repeating |
| `external_side_effect` | External sends or writes may be uncertain; preserve effect evidence |

Platform actions additionally use `ActionDescriptor.platform_action(...)`. The descriptor owns approval, while execution policy controls duplicate suppression, batch stopping, and uncertain-effect reporting. Names never substitute for these declarations. `UNKNOWN`, `PARTIAL`, and `COMMITTED` effects block blind automatic replay.

### Illustrative read-only plugin

This example performs local arithmetic, not a network request or physical task. Registration and installation remain separate operations.

```python
from typing import Any
from leapflow.plugins.protocol import ToolMetadata

class UnitConversionPlugin:
    plugin_id = "unit_conversion"
    category = "general"
    dependencies: list[str] = []

    def bind_runtime(self, **deps: Any) -> None:
        pass

    @property
    def tools(self) -> list[ToolMetadata]:
        return [ToolMetadata(
            name="millimeters_to_meters",
            description="Convert a length in millimeters to meters.",
            parameters_schema={
                "type": "object",
                "properties": {"length_mm": {"type": "number"}},
                "required": ["length_mm"],
                "additionalProperties": False,
            },
            handler=self.convert,
            execution_policy="read_only",
            x_leapflow={"category": "general", "risk_level": "read_only"},
        )]

    async def convert(self, length_mm: float) -> dict[str, float]:
        return {"length_m": length_mm / 1000.0}

plugin = UnitConversionPlugin()
```

A real adapter must additionally validate its domain inputs, return typed expected failures, and bound external calls. A conversion result does not establish the accuracy of a sensor or a calibration.

## Binding, ownership, and cleanup

Declare runtime services in `dependencies` and receive available matching services through `bind_runtime(**deps)`. Accept unknown keyword arguments. Do not open clients, perform I/O, load heavy optional SDKs, or capture global settings at import time.

Common injected services include `settings`, `effect_scope`, file/desktop/approval gates, capability catalog services, memory, gateway, model services, and owned learning stores. Their availability depends on runtime composition. A dependency name grants no permission to use another caller's data.

Session-sensitive operations resolve the active `ToolExecutionContext`. Its callbacks provide the caller's capability snapshot, progress sink, evidence, research notes, and child runner. Shared daemon services and the template engine do not own conversation history or artifacts.

- Register clients, subscriptions, tasks, dynamic factories, codecs, and contracts with the scope that created them.
- Release short-lived handles in `finally`; use `EffectScope` for longer-lived effects.
- Dynamic interceptor registration is process-shared and needs explicit unregister/undo cleanup.
- Expected failures retain source, category, recoverability, and effect state. Unexpected local defects are not provider failures.
- Async handlers must keep blocking I/O off the event loop. The common invocation adapter supports keyword arguments, supported single-mapping signatures, and empty-argument calls; it does not retry an internal `TypeError` with another signature.
- Telemetry and optional bookkeeping must not alter a completed turn or provider retry behavior.

## Discovery and callable admission

The sequence is discovery → unique-ID registration → dependency binding → schema/handler publication → activation → per-turn snapshot → governed dispatch → usage/trust recording.

Profile files live under `~/.leapflow/profiles/PROFILE/plugins/` and are rediscovered at boot. Disabled configuration is respected. Dependency-bearing fibers wait for their providers; isolated draft candidates expose no live handlers until promotion.

Under `agent.admission_policy: demand_driven`, fresh turns expose discovery and policy-required emergency controls. `tool_describe(tool_name="...")` activates exact tools from the owning catalog snapshot. Skill dependencies or validated current-turn plans may preload exact tools. Follow-up turns retain exact tools the same session already used, not entire categories.

Registration alone grants no callability. Unloaded tools return recoverable `capability_unavailable` with a discovery route. The `legacy` rollout value changes disclosure only, not caller ownership or approval. Each turn retains its selected handlers during reload; disposed resources can still make those handlers fail. A snapshot is not a completion guarantee or a replay permit.

## Distribution, validation, and security

A marketplace manifest declares identity, semantic version, author, entry-point module, plugin type, requirements, and minimum runtime version. `checksum_sha256` binds bytes; Ed25519 signatures establish authenticity only relative to trusted signer keys. The signed UTF-8 payload is `name|version|entry_point|checksum_sha256`.

Local sources contain `manifest.json` and the entry-point module. HTTP registries expose plugin lists, manifests, and source. The supplied marketplace HTTP server is a prototype, not a production authentication or rate-control service.

| Compatibility verdict | Interpretation |
|---|---|
| `COMPATIBLE` | Declared interfaces match; remaining validation still applies |
| `ADAPTABLE` | Review bridge requirements; the verdict does not build an adapter |
| `PARTIAL` | Only a reported subset is usable |
| `INCOMPATIBLE` | Unsupported responsibility or contract; refuse installation |

Inspect the full report and `is_installable()`. A converted manifest is not an executable bundle; restricted discovery and bundle prerequisites still apply.

Validation covers syntax, structure, import, Protocol conformance, and bounded sandbox smoke behavior. Untrusted plugins default to subprocess isolation, with no host-side runtime dependencies and a default 30-second invocation timeout. This is not a general CPU/memory quota or proof of safe behavior for all inputs.

Plugin mutations use the centralized management policy, with no permanent grants. Eligible `PRODUCTION` reload has a narrow exemption; it does not cover installation, rollback, disable, enable, or removal. Generation, preview, validation, and installation are distinct outcomes. Proposal-backed installation consent binds the exact artifact, identity, requirement, and mutation. Consult installed command help for user-initiated generation behavior; do not infer permission from a prose request or reuse approval for changed code.

Configuration includes `disabled_plugins`, `plugin_generation_enabled`, `plugin_install_dir`, `plugin_marketplace_root`, `plugin_marketplace_url`, and `plugin_marketplace_trusted_pubkeys`. Use live `plugin_remove` for disposal and optional source deletion. A low-level marketplace uninstall only removes files.

## Model and selection extensions

### Primary providers

A provider plugin declares identity, supported models, capabilities, and `create_provider(config)`. Advertise actual streaming, tools, vision, thinking, context capacity, and credential rotation. Preserve `LLMChatResponse.inference_call_id` through wrappers and propagate observed token/cache usage before extracting domain payloads.

Per-attempt accounting shares one logical call ID across retries. Opaque providers produce `call_boundary` receipts with incomplete attempt counts; missing token usage stays unknown. Streaming accounting must not hold ContextVar tokens across yields. Specialist accounting avoids duplicate primary-provider records. Private receipts contain no prompts or images and remain caller-scoped.

### Selection policies

`SelectionPolicyPlugin.create(params, deps)` returns a registry-owned policy with `select(requirement, eligible, context)` and `observe(requirement, chosen_tool, reward)`. The framework supplies nonempty, prefiltered candidates. Policies cannot override hard exclusions; optional scorers apply only where composed.

Built-ins include `greedy`, `thompson`, `ucb1`, and `bucketed`. Learning requires competing eligible candidates. Explain selection through `SelectionOutcome.reason` and mark deliberate exploration. `RewardSignal.value=None` is missing information, not failure. Persist state through `PolicyDeps.stats_store`; keep selection reads on the hot path and observation writes on the cold path. A selection policy executes no tool and confers no trust or approval exemption.

### Structured model services

Specialists use profile-only `llm.services`, `model_describe`, and `model_query`. They do not require a new tool per model. [Models and Read-Only Specialists](../../guide/models/) documents declaration and bounded checks.

| Contract | Responsibility |
|---|---|
| `StructuredModelClient` | Cached description, generation-pinned acquisition, owned close |
| `ServiceHandle` | Immutable specification/revisions, bounded invocation, close |
| `ServiceCodec` | Provider-native encoding and strict structured decoding |
| `TaskContract` | Input/output schemas, semantic validation, evidence references, revision, classification |
| `ModelBackend` | Device-side model binding through existing model service interfaces |

The runtime owns retry, deadline, byte/decompression, concurrency, queue, and cleanup limits. Defaults are 5 seconds, one attempt, one in-flight request, no queue, 8 MiB request, 2 MiB response, and 1,024 output tokens. Calls are nonstreaming; actual human approval waits are excluded from inference work time. Providers must support an owned bounded client, disabled SDK retries, and asynchronous close; unsupported capabilities refuse admission.

`json.v1` rejects duplicate keys, excessive nesting, truncation, malformed output, and schema violations. Strict wire schemas must be closed and explicitly typed; unsupported schemas refuse before HTTP, with no silent output-format downgrade. Optional nullable wire fields normalize only where the domain permits absence. Contract/provider/codec identities are pinned, and withdrawal invalidates pending and late results.

Generated tool calls remain data. Unknown candidate IDs refuse; predictions are hypothetical, teacher evaluations are assessments, and unqualified scores are not calibrated probabilities. Physical `action_chunk` results cannot execute through `model_query`. Native policy execution additionally requires qualified serving metadata, checkpoint identity, embodiment evidence, and the existing hardware controls, without transparent action-model failover.

## Evidence and learned-task extensions

Finite media resolvers return caller-owned `AcquiredMedia` with the exact interval, digest, redacted provenance, and all acquisition bytes, including redirects and pages. Bind `media_source_resolvers`, `settings`, and `effect_scope`; register once and attach the undo callback. Conflicting overrides refuse. Withdrawal invalidates pending results without an alternate resolver fallback.

Every derived HTTP target uses existing network policy and caller consent. Site support grants no credentials, JavaScript/DRM bypass, recursive crawling, browser fallback, automatic installation, or recording/motion authority. Media import shares budgets across sources, retries, refinements, and alignment. Historical clocks and live views remain distinct.

Task-aware skills declare `metadata.leapflow.task_contract` with `path: task.json` and exact SHA-256. `leapflow.task.v1` is descriptive, not executable. Activation freezes the validated Markdown/JSON pair; declared missing/mismatched companions refuse, while undeclared legacy documents remain unassessed.

`media_learning.skill_reference(task_digest, subtask_id, reference_ids, max_bytes)` resolves one to four owned historical handles through `TaskEvidenceReader`. It requires the active frozen task and retained admitted sources. A handle or digest grants no locator access, current-state proof, or model-egress consent.

Sensitive artifacts are private, nonsyncable, checksum-bound, TTL-limited, and scoped to profile/workspace/session. Recheck ownership, expiry, and checksum around approval and reads. Paths, URLs, and inline images cannot substitute for artifact authority. Loopback alone does not prove local processing; unknown locality refuses sensitive evidence.

Private RECORD admission uses the normal typed normalization/privacy boundary and scoped noise/dedup controls. It returns a receipt without broadcasting, global memory, or decision activation. Image retention needs separate approval and an owned cache. Cancellation suppresses late references and schedules cleanup for unpreemptible work.

Consultation references attribute adopted, overridden, or unused advice; they grant no permit. Only verified node plans establish plan identity. Native measurements, model-assessed conditions, user observations, and unverified whole-task outcomes remain distinct. Child sessions own their evidence and consultation authority even when inference cost is merged into parent totals.

## Integration limits and validation

Active-source shutdown is owned by its active-source/perception lifecycle, not universally by `PluginFiber`. Health findings are advisory; automatic remediation is not implied. Scope cleanup cannot force-preempt native compute, thread-backed I/O, or external servers.

Validate invalid arguments, timeout, cancellation, discovery, disable/re-enable, reload, duplicate identity, restart, and cleanup. Exercise approval routing and two concurrent workspaces when changing shared catalogs. For device work, use [Hardware and Skill Extensions](../hardware/), [Peripheral Integration Reference](../../hardware/peripheral-reference/), and [Device Readiness Reference](../../hardware/readiness-reference/). Interface conformance is necessary evidence, not measured task effectiveness.
