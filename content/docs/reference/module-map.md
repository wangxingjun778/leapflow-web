---
title: Module Map and Protocols
weight: 2
---

LeapFlow is one distribution with three top-level packages under `src/`: `leapflow` (the runtime), `benchmarks` (the qualification suite), and `leapcalib` (compute-only calibration solvers). `leapspace` ships inside the distribution behind the optional `leapspace` extra.

## `src/leapflow`

| Package | Owns |
|---|---|
| `engine/` | The OODA loop and its sub-packages: `recovery/`, `context/`, `task_planning/`, `tools/`, `session/` |
| `cli/` | `leap` entry point, TUI, slash-command registry, command handlers |
| `daemon/` | `leapd`, RPC, transport, multi-client state |
| `config.py`, `config_loader.py`, `config_service.py`, `config_transaction.py` | Settings, layered loading, durable writes |
| `layout.py` | Profile directory layout (the only place that knows paths) |
| `plugins/` | ToolPlugin contracts, registry, scoped registry, sandbox, marketplace |
| `tools/` | What tools do: file, shell, terminal, web, SCM, config, gateway dispatch |
| `skills/` | Skill storage, matching, teach-mode distillation |
| `perception/` | Signal sources, active sources, CV processors, encoding, extraction, sampling, storage |
| `signal_fusion/` | SNR filtering, deduplication, causal fusion |
| `memory/` | Working, episodic, and distilled memory |
| `llm/` | Provider base, provider registry, OpenAI-compatible and Anthropic transports, prompt cache |
| `gateway/` | Platform-neutral core plus `adapters/`, `normalizers/`, `validators/`, `action_packs/` |
| `platform/` | Host platform adapters and app connectors |
| `hardware/` | HCP (`context.py`, `transport.py`), LHP (`lhp/`), `transports/`, `skills/`, `drivers/`, `providers/` |
| `robot/` | LeRobot-derived arm facade behind the `robot_arm` transport |
| `security/` | Risk levels, approval gate, permits, policies |
| `evolution/` | Action evidence, session finalization, durable teacher jobs, deferred effect verification, and causal ledger |
| `learning/` | Media evidence and understanding, learnability, capability alignment, task artifacts, document revisions, physical episodes, and trust |
| `copilot/`, `world_model/` | Copilot autonomy, retrospective trajectory evaluation, and task guidance |
| `dashboard/` | LeapBoard server, SDUI templates, device pages |
| `domain/` | `PluginFiber`, `EffectScope`, value types shared across packages |
| `storage/`, `cache/`, `hub/`, `recording/`, `telemetry/`, `monitor/`, `scheduler/`, `analysis/`, `causal/`, `privacy/`, `performance.py` | Persistence, caching, skill hub, episode recording, telemetry, findings, scheduling |

## Extension Protocols

| Protocol | Module | Entry point |
|---|---|---|
| `ToolPlugin` | `plugins/protocol.py` | Profile install or built-in list |
| `SelectionPolicyPlugin` | `plugins/selection_policy.py` | registry |
| `LLMProviderPlugin` | `llm/provider_registry.py` | `leapflow.llm_providers`; the provider call base in `llm/base.py` is an ABC |
| `GatewayAdapterPlugin` → `PlatformAdapter` | `gateway/adapter_registry.py`, `gateway/protocol.py` | `leapflow.gateway.adapters` |
| `ExecutionBackend`, `BackendEventSource`, `ActionDiscovery`, `AppConnector`, `PlatformEventNormalizer` | `gateway/connectors/protocol.py` | action packs, adapters |
| `SignalSource`, `ActiveSignalSource`, `CVProcessor` | `perception/` | registry |
| `FrameStore` | `perception/storage/frame_store.py` | explicit |
| `HardwareContextProvider` | `hardware/providers/` | `leapflow.hardware.providers` |
| `HardwareTransport`, `FrameTransport` | `hardware/transport.py` | `leapflow.hardware.transports` |
| `NodeSkill`, `PreparedPlanningSkill`, `PlanningAlternativesSkill`, `PlanConfirmationSkill`, `ProvidingSkill` | `hardware/skills/` | `leapflow.hardware.skills` |
| `RecoveryStrategy`, `RecoveryAuditSink`, `CheckpointStore`, `DriftVerifier` | `engine/recovery/` | priority registration |
| `HubBackend` | `hub/protocol.py` | registry |
| `MediaSourceResolver` | `learning/media_source.py` | Resolver registry; resolves bytes without granting evidence access |
| `MediaLearningOperation` | `learning/media_import.py` | Shared finite import operation for CLI, TUI, and tools |
| `LearnabilityAssessor`, `FlowAligner` | `learning/learnability.py`, `learning/flow_alignment.py` | Assessment and advisory correspondence interfaces |

## Dependency rules the tests enforce

- Plugin core never imports a tool module; only `plugins/tool_plugins/` wraps implementations.
- Gateway core never imports a platform SDK.
- HCP core never imports LHP; LHP imports HCP types.
- Core engine depends on Protocols, never on concrete providers, adapters, or transports.
- Modules communicate through typed events on `EventBus`, not imports.

{{< source "tests/test_architecture_contracts.py" "src/leapflow/plugins/" "src/leapflow/perception/" "src/leapflow/hardware/" "src/leapflow/gateway/" >}}
