---
title: Signal and Gateway Extensions
weight: 3
---

A signal extension supplies observations without creating a separate route to reasoning or memory. Choose a stateless transform for delivered events, or an active source for a connection that owns ongoing observation. Both use shared admission and scope controls; domain-specific processing remains appropriate for images, messages, and measurements.

## SignalSource: stateless transform

Use `SignalSource` when you can turn an already-delivered event into a signal without holding resources.

| Member | Role |
|---|---|
| `channel_id` | Primary channel, gated by `signal_channels` |
| `event_types` | Raw event types this source handles |
| `bypasses_privacy` | Must be `False` for anything that observes user content |
| `transform(event, ctx)` | Returns an `InteractionSignal` or `None` |

The supplied transform context includes time, app identity, enabled channels, and privacy-sensitive applications. Use it to respect the same scope controls as other sources. Keep resource ownership and subscription state outside the transform.

## ActiveSignalSource: long-running emitter

Use `ActiveSignalSource` for listeners, pollers, webhooks, and device feeds.

| Member | Contract |
|---|---|
| `source_id`, `channel_id` | Identity and gating channel |
| `start(emit)` | Called once; must return promptly. Spawn tasks or threads for the long-running work. |
| `emit(signal)` | Thread-safe and non-blocking; may drop on overflow. Marshals onto the event loop. |
| `stop()` | Called once at teardown; idempotent; completes within `active_source_shutdown_timeout_s` (default 5 s) |

Keep blocking I/O off the event loop and use the provided emitter rather than updating shared observation state directly. Treat overflow as a possible evidence gap: a source must not claim complete coverage when observations were dropped.

## Gateway adapter plugin

A platform integration is an extension of the Observe/Orient boundary, not a messaging feature. Implement `GatewayAdapterPlugin` (`platform_id`, `display_name`, `config_schema`, `create_adapter(config)`) and expose it through the `leapflow.gateway.adapters` entry-point group, or register explicitly. The adapter implements `PlatformAdapter`; the manifest declares what the platform needs (credentials, setup guide, options), the plugin declares how to instantiate it.

Available platform options include Feishu, DingTalk, Telegram, a generic webhook, and an API server; installed dependencies and configuration determine availability.

Rules that apply to every adapter:

- Inbound events are normalized into `BackendEvent` → domain message/event, then classified. Message events may enter Decide; lifecycle and signal events are stored or routed without an LLM call; ignored events (self-message, duplicate, blocked scope) are explicit.
- Short-lived actions (`ExecutionBackend`) and long-running observation (`BackendEventSource`) are separate objects. Do not put a polling loop inside an action backend.
- Authentication, send semantics, and schema normalization belong in the adapter; approval, audit, session isolation, and memory integration belong to gateway core.
- Vendor specifics — scope names, auth commands, console URLs, error JSON, recovery playbooks — live in the platform's sub-package or action pack, never in a core module.

## Validate the extension

Check delivery, duplication, privacy exclusions, scope isolation, reconnect behavior, queue overflow, and bounded shutdown independently. Verify that an actionable message can start a task while a lifecycle event or private recording does not.

For gateways, test inbound and outbound directions separately. Simulate a send timeout and confirm that recovery checks delivery before repeating a non-idempotent action. Retain redacted diagnostics for each result; connection success alone is insufficient evidence of correct routing.
