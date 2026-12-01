---
title: Signal and Gateway Extensions
weight: 3
---

Every event source — IM, OS events, clipboard, web, cameras, instruments — enters through one pipeline: normalize to a typed signal, filter for SNR, gate for privacy and safety, then route. A source that reaches the OODA loop by another path is a design failure. This page covers the two seams an external event source uses.

## SignalSource: stateless transform

Use `SignalSource` when you can turn an already-delivered event into a signal without holding resources.

| Member | Role |
|---|---|
| `channel_id` | Primary channel, gated by `signal_channels` |
| `event_types` | Raw event types this source handles |
| `bypasses_privacy` | Must be `False` for anything that observes user content |
| `transform(event, ctx)` | Returns an `InteractionSignal` or `None` |

`SignalTransformContext` carries the gating state — current time, previous and current app, enabled channels, privacy-sensitive apps — so your source reproduces the same privacy behaviour as built-ins. EventBus subscription and lifecycle stay in `PerceptionSession`; do not add state here.

## ActiveSignalSource: long-running emitter

Use `ActiveSignalSource` for listeners, pollers, webhooks, and device feeds.

| Member | Contract |
|---|---|
| `source_id`, `channel_id` | Identity and gating channel |
| `start(emit)` | Called once; must return promptly. Spawn tasks or threads for the long-running work. |
| `emit(signal)` | Thread-safe and non-blocking; may drop on overflow. Marshals onto the event loop. |
| `stop()` | Called once at teardown; idempotent; completes within `active_source_shutdown_timeout_s` (default 5 s) |

Blocking I/O must run through `run_in_executor`. Emission flows through a bounded queue into `SignalBuffer.record()` and `CausalFusionPipeline.fuse()`, which is the only way to serialize causal-graph mutation across sources.

## Gateway adapter plugin

A platform integration is an extension of the Observe/Orient boundary, not a messaging feature. Implement `GatewayAdapterPlugin` (`platform_id`, `display_name`, `config_schema`, `create_adapter(config)`) and expose it through the `leapflow.gateway.adapters` entry-point group, or register explicitly. The adapter implements `PlatformAdapter`; the manifest declares what the platform needs (credentials, setup guide, options), the plugin declares how to instantiate it.

Built-in references: Feishu, DingTalk, Telegram, a generic webhook, and `api_server`.

Rules that apply to every adapter:

- Inbound events are normalized into `BackendEvent` → domain message/event, then classified. Message events may enter Decide; lifecycle and signal events are stored or routed without an LLM call; ignored events (self-message, duplicate, blocked scope) are explicit.
- Short-lived actions (`ExecutionBackend`) and long-running observation (`BackendEventSource`) are separate objects. Do not put a polling loop inside an action backend.
- Authentication, send semantics, and schema normalization belong in the adapter; approval, audit, session isolation, and memory integration belong to gateway core.
- Vendor specifics — scope names, auth commands, console URLs, error JSON, recovery playbooks — live in the platform's sub-package or action pack, never in a core module.

## Where new sources are tested

`tests/test_architecture_contracts.py` checks dependency direction; `tests/test_im_signal_sources.py` and `tests/test_gateway_adapters.py` show the expected shapes for a source and an adapter.

{{< source "src/leapflow/perception/signal_source.py" "src/leapflow/perception/active_signal_source.py" "src/leapflow/gateway/adapter_registry.py" "src/leapflow/gateway/protocol.py" >}}
