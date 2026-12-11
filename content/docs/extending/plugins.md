---
title: Write a Tool Plugin
weight: 1
---

A tool plugin adds agent-callable operations through a declared interface. It describes what each tool accepts, what it returns, and which effects it may produce. The runtime supplies discovery, approval, execution policy, and lifecycle management.

Use a tool plugin for an action or query. Use a [signal source](../signals-and-gateways/) for a long-running observation stream, or a [hardware extension](../hardware/) for device access. The [Plugin Development Specification](../plugin-development/) provides the complete Protocols, deployment and security contracts, configuration tables, and an illustrative end-to-end plugin.

## Define the contract

The following interface sketch summarizes the tool-plugin contract; it is not a complete installation example:

```python
@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str
    category: str
    tools: list[ToolMetadata]
    dependencies: list[str]

    def bind_runtime(self, **deps: Any) -> None: ...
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

`ToolMetadata` is the single source of truth for both schemas and handlers:

```python
from dataclasses import dataclass, field
from typing import Any, Callable

@dataclass(frozen=True)
class ToolMetadata:
    name: str
    description: str
    parameters_schema: dict[str, Any]
    handler: Callable[..., Any]
    x_leapflow: dict[str, Any] = field(default_factory=dict)
    mutates_state: bool = False
    execution_policy: str = ""
```

The sketch omits the runtime's `to_openai_schema()` method. That method emits an OpenAI function-calling schema and folds nonempty execution policy and mutation declarations into `x_leapflow` for schema-only consumers.

| Additional metadata | Meaning |
|---|---|
| `schema_cost` | Low, medium, or high schema-token cost hint |
| `requires_approval` | Whether execution requires ordinary action approval |
| `execution_policy` | `read_only`, `mutating_idempotent`, `mutating_once`, or `external_side_effect` |

Generated metadata must supply a dictionary with `category` and `risk_level`. Validation rejects missing metadata, malformed schemas, noncallable handlers, and mutations without the required approval/idempotency declarations. Omitted disclosure defaults to `on_demand`, independently of risk or schema size. Undeclared execution policy fails safe as an external side effect; name-based inference is not supported.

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

## Runtime binding and caller ownership

Declare dependency names, then receive only the available matching services through `bind_runtime`. Do not open clients, import heavy optional SDKs, capture global settings, or perform network/file I/O at import time.

```python
from typing import Any

class ExampleBinding:
    dependencies = ["settings", "file_read_gate", "effect_scope"]

    def bind_runtime(self, **deps: Any) -> None:
        if "settings" in deps:
            self._settings = deps["settings"]
        if "file_read_gate" in deps:
            self._read_gate = deps["file_read_gate"]
        if "effect_scope" in deps:
            self._scope = deps["effect_scope"]
```

Common services include `memory_manager`, `llm_provider`, `plugin_approval_gate`, `plugin_generation_enabled`, `plugin_install_dir`, `marketplace_client`, `marketplace_trusted_pubkeys`, `gateway_server`, `research_ledger`, `reentry_scheduler`, `file_read_gate`, `file_write_gate`, `desktop_gate`, `capability_catalog_provider`, `subagent_manager`, `model_services`, `model_approval_gate`, `settings`, `effect_scope`, `event_bus`, `trajectory_store`, `artifact_store`, `doc_store`, `skill_index`, and `media_source_resolvers`. Availability depends on runtime composition; a declared name is not a permission grant.

Session-sensitive operations use the active `ToolExecutionContext`, not a shared template engine or a most-recent-session fallback. Its caller-bound callbacks provide filtered capability snapshots, progress, research notes, bounded evidence details, and the owning child runner. `tool_describe(include_observations=True)` explicitly retrieves scoped history; ordinary description does not. `session_detail(message_ids=[...])` selects at most 32 exact messages with bounded content and truncation metadata. Missing evidence cannot be replaced with another client's data.

Unified delegation runs the same execution loop in a fresh child session with its own prompt, memory, compression, and dispatch state. Only explicitly delegated context crosses the boundary. Parent artifact references and approval authority are not inherited. `delegate_task` returns the persisted child identity, tool calls, and terminal status, including classified failures or cancellation. Costs can be merged into parent accounting without transferring evidence authority.

## Handler and failure semantics

Use asynchronous handlers returning structured results. The shared adapter supports both generated keyword-argument handlers and legacy single-`params: dict` handlers, including empty-argument calls. Expected refusals return classified failure data; unexpected internal defects remain exceptions for the recovery boundary to classify.

Declare effects on `ToolMetadata`, not by tool name. Platform actions use an `ActionDescriptor.platform_action(...)` and `external_side_effect` policy. The descriptor owns approval; execution policy controls batch stopping, duplicate suppression, and uncertain-effect reporting. An error does not establish that a send or mutation did nothing. Idempotent mutations converge under repeat; one-shot or uncertain external effects require verification first.

Use typed public APIs, English comments, and explicit exception types. Telemetry must never fail a turn or turn a local bookkeeping defect into a provider failure.

## Discovery, activation, and reload

The runtime sequence is discovery → unique-ID registration → dependency binding → schema/handler publication → operational activation → per-turn snapshot → governed dispatch → usage/trust recording.

- Built-in package discovery, profile-scoped files, marketplace installation, and explicit registration support tool plugins. `ToolPlugin` has no setuptools entry-point discovery group.
- Profile files live under `~/.leapflow/profiles/PROFILE/plugins/`. They are rediscovered at boot, respecting disabled-plugin settings. File-backed loading supports reload without a global import-path change.
- Dependency-free fibers can activate immediately; dependency-bearing fibers wait for their providers. Isolated `DRAFT` candidates publish no live handlers before promotion.
- Each turn freezes its own handler/catalog snapshot. Reload updates future turns; it does not substitute handlers inside an already-running turn. Snapshot consistency is not a guarantee that disposed resources remain usable or that an in-flight mutation completes.

Under `agent.admission_policy: demand_driven`, fresh turns expose `self_describe`, `tool_search`, `tool_describe`, `capability_expand`, and policy-required emergency controls. A known name can go straight to `tool_describe(tool_name="...")`. Its `activate_tools` names resolve against the owning frame's catalog, never arbitrary schema bodies. Independent descriptions may be batched.

Exact dependencies of an invoked skill or a validated current-turn plan may preload tools. Follow-up turns retain only exact tools the same session already used; sibling tools do not preload by category. Native and text-fallback dispatch report recoverable `capability_unavailable` with a discovery route for unloaded tools. The `legacy` rollout value changes disclosure only, not ownership, finalization, or isolation. Activation grants no approval, trust, or side-effect exemption.

### Interceptors and cleanup

`ToolExecutionPipeline` supports waterfall hooks:

```python
@runtime_checkable
class ToolInterceptor(Protocol):
    async def before(self, context: dict[str, Any]) -> dict[str, Any]: ...
    async def after(self, context: dict[str, Any], result: Any) -> Any: ...
```

Interceptors can provide audit, timeout, rate-control, or redaction behavior. Registration is process-shared. A dynamically registering plugin must explicitly unregister on disposal or attach the undo effect to its scope; automatic scope removal is not assumed. Do not install a second approval path alongside the existing action authority.

## Distribution and compatibility

A marketplace manifest declares `name`, semantic `version`, `author`, `description`, `entry_point`, `plugin_type`, dependencies, and minimum LeapFlow version. Integrity uses `checksum_sha256`; authenticity uses an Ed25519 signature and a trusted signer key. The signed UTF-8 payload is `name|version|entry_point|checksum_sha256`. A checksum proves byte identity, not a trusted publisher or safe behavior.

Sources can be a local directory containing `manifest.json` and the entry-point module, or an HTTP registry exposing plugin lists, manifests, and source. The supplied marketplace HTTP server is a prototype, not a production-readiness claim.

Compatibility assessment checks manifest, category, interface, dependencies, execution model, and security before marketplace file writes:

| Verdict | Operator interpretation |
|---|---|
| `COMPATIBLE` | Declared compatibility permits the remaining installation checks |
| `ADAPTABLE` | Review adaptation notes; compatibility does not perform the adaptation |
| `INCOMPATIBLE` | Installation is refused before writing the artifact |

Validation also checks syntax, import/structure, Protocol conformance, and bounded sandbox smoke behavior. Untrusted plugins default to isolation with restricted dependencies and a bounded invoke timeout; a smoke pass does not certify all future behavior. Review remote source, credentials, platform requirements, and external effects separately.

Generation uses the configured LLM and generation setting. Preview/dry-run modes allow inspection without installation; inspect current command help for flags. Proposal-backed installation approval is bound to the exact artifact, identity, requirements, and mutation. Neither a generation request nor changed source can reuse unrelated installation authority. Generated candidates begin at `DRAFT`.

Configuration includes `disabled_plugins`, `plugin_generation_enabled`, `plugin_install_dir`, `plugin_marketplace_root`, `plugin_marketplace_url`, and `plugin_marketplace_trusted_pubkeys`. Inspect the installed configuration descriptions for defaults and effective paths. Use live `plugin_remove` for disposal and optional source deletion; a marketplace file-uninstall primitive alone cannot clean up a running fiber.

## Other extension contracts

| Capability | Contract and discovery |
|---|---|
| Primary LLM provider | `LLMProviderPlugin`; `leapflow.llm_providers` |
| Alternative tool selection | `SelectionPolicyPlugin`; `leapflow.selection_policies` |
| Stateless or active observations | [Signal and Gateway Extensions](../signals-and-gateways/) |
| Frame-pair visual difference | `CVProcessor.process(frame_a, frame_b, **kwargs)` with `processor_id` and `description` |
| Frame persistence | Runtime-checkable `FrameStore` through explicit registration |
| Peripheral and node skill | [Hardware and Skill Extensions](../hardware/) |
| Structured read-only model | [Specialist declarations](../../guide/models/#specialist-declarations) |

### Primary provider accounting

A provider plugin declares provider identity, model support, capabilities, and `create_provider(config)`. These discovery contracts use Protocols; the main inference provider base remains an ABC. Advertise actual streaming, tools, vision, thinking, context, and credential-rotation support, not capabilities inferred from the model name.

Carry `LLMChatResponse.inference_call_id` intact through wrappers. Per-attempt accounting uses one logical call ID across retries, retains observed usage before payload extraction, and must not alter retry behavior. Streaming recorders must not hold ContextVar tokens across yields. Propagate provider cache-read/cache-creation token fields when available.

Opaque providers are counted as `call_boundary` with unknown inner retry count; observed attempts are a lower bound and missing token usage remains unknown. Specialist runtime accounting suppresses duplicate primary-provider records. Receipts contain no prompts/images and remain privately admitted within the originating profile, workspace, and session.

### Selection policies

`SelectionPolicyPlugin.create(params, deps)` returns a policy with `select(requirement, eligible, context) -> SelectionOutcome` and `observe(requirement, chosen_tool, reward)`. Configure its ID through `selection.policy`. Built-ins include `greedy`, `thompson`, `ucb1`, and `bucketed`; learning needs competing eligible candidates to be meaningful.

The framework passes nonempty, prefiltered candidates. A policy cannot trade away a hard constraint; optional scorers apply only where composed. Explain the choice in `SelectionOutcome.reason`, distinguishing deliberate exploration with `explored`. `RewardSignal.value=None` means unknown, not failure; only confirmed `observed_effect` supports an effect reward.

Registration is first-wins and instances are registry-owned, not rebuilt for each call. Persist posteriors through `PolicyDeps.stats_store`. Keep `select` on the memory-backed hot path and observation writes on the cold path. This trusted core extension executes no tool itself and has no tool-plugin sandbox, approval, or progressive-trust exemption to confer.

## Finite media resolvers and learned task references

An installed adapter can bind `media_source_resolvers`, `settings`, and `effect_scope`, register one explicit `local` or `http` resolver, and attach the returned undo callback to its scope. Conflicting overrides are refused; each import pins resolver identity, and withdrawal invalidates pending/late acquisition rather than silently trying another adapter.

Return caller-owned `AcquiredMedia` with exact source interval, digest, bounded redacted provenance, and complete `acquisition_bytes`, including redirects, pages, and media bodies. The importer validates ownership, limits, decoding, and private admission. Every derived HTTP target uses ordinary network policy and caller approval. Site support grants no credentials, JavaScript/DRM bypass, recursive crawl, browser fallback, automatic installation, recording loop, or execution authority. Retention and model egress remain separate decisions.

`learn_from_media` shares byte, duration, active-work deadline, and model-call budgets across sources, retries, refinement, and alignment. Human approval waits are excluded only by the existing task-local approval mechanism. The plugin reports stages to its originating output sink and starts no recorder or motion. Multiple sources use validated structured meanings for composition; source clocks and roles remain separate.

Task-aware skills declare `metadata.leapflow.task_contract` with `path: task.json` and exact SHA-256. The `leapflow.task.v1` companion is descriptive, not an executable TaskGraph. Activation freezes the validated Markdown/JSON pair; a missing or mismatched declared companion refuses activation, while undeclared legacy documents remain unassessed.

`media_learning.skill_reference(task_digest, subtask_id, reference_ids, max_bytes)` resolves one to four historical handles through `TaskEvidenceReader`. It needs the active frozen task and owned retained sources. A digest grants no access, fresh-state proof, or egress. Cancellation and scope disposal suppress late references and clean owned caches.

Historical refinement stays inside the selected original interval. Optional live alignment observes only admitted read-only selected-workcell image contracts; a denied read preserves explicit gaps, never starts calibration or alternate access. Supported supplemental contributions enter the existing exact-base review queue; reinforcement does not rewrite content or increase runtime maturity. Changed base revisions require reassessment, and accepted changes remain reversible.
