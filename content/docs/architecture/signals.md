---
title: Signal Boundary
weight: 2
---

A bespoke ingestion path is a design failure. Every event source must enter as a typed signal through the same boundary, where it is normalized, admitted, and routed before it can influence a decision.

## Common metadata, independent payloads

`SystemEvent` provides a common index through `source`, `event_type`, `timestamp`, and `priority`. Its payload can carry semantic actions, derived observations, or evidence references; raw images and high-rate measurements remain owned by their domain objects.

- `InteractionSignal` and `Keyframe` link interactions to visual time anchors.
- `Frameset` and `ImagePlane` represent capture cycles and image planes.
- `Reading` preserves value, unit, quality, and sequence; `Channel` declares representation, rate, and operating limits.
- Wall-clock time supports cross-source records and audit. Monotonic time measures local intervals and freshness; it is not compared directly across processes.

## Source kinds

| Kind | Implementation | Constraint |
|---|---|---|
| Resource-holding sources | `perception/active_sources/` | Must implement `ActiveSignalSource`; connections and background tasks register with `EffectScope` and release LIFO on unload |
| Stateless transforms | `perception/signal_source.py` | Pure functions `(event_type, payload, ctx) → InteractionSignal`; no lifecycle |
| IM platforms | `gateway/connectors/` → `BackendEvent` | Vendor SDKs stay in `adapters/`, `normalizers/`, `validators/<platform>.py` |
| Physical devices | `hardware/drivers/` | Vendor SDKs load lazily in the process that owns the device |
| Human | `recording/`, TUI input, IM messages | Recording is non-intrusive: events in scope are retained and suspicious noise annotated, not dropped at capture |

## Normalization

`EventNormalizer` maps a raw platform event to a `SystemEvent`: event type, priority (`CRITICAL`/`HIGH`/`NORMAL`/`LOW`/`DEFERRED`), semantic action, and source. Producer-supplied canonical types (`gateway.`, `daemon.`, `hw.` prefixes) skip re-normalization but not privacy or admission checks. Unmappable events become `internal.unmapped`.

## Admission and routing

Different mechanisms apply at different boundaries rather than as one fixed filter chain:

| Boundary | Behavior |
|---|---|
| `EventBus.emit()` | Normalize → configurable privacy admission → memory, subscribers, batch consumers. Memory dedup window is 2 s keyed on `event_type:source`; it does not block subscribers from duplicates |
| Monitor, watch, LeapBoard | `SignalNoiseGate` filters display and wakeups by path, suffix, and burst; it is not a global EventBus dropper |
| Hardware-derived events | `HardwareEventClass` separates `REFLEX` (fast safety), `DELIBERATIVE` (decision), and `RECORD` (recording). Raw high-rate readings do not enter `SignalBuffer` or the causal graph directly |
| Private RECORD observations | `EventBus.admit_record()` reuses normalization and privacy, then applies noise gating, scoped dedup, and metadata validation. It returns a `RecordAdmission` without broadcasting, entering global memory, or triggering an LLM |

A `RecordScope` must carry profile, workspace, and session. Image bytes stay in the caller's short-term cache; only metadata crosses the admission boundary.

## Storage and anchoring

- `EventBus` → episodic and working memory → promotion to semantic memory.
- `SignalBuffer` accumulates lightweight time anchors (click coordinates, app switches, clipboard) between frame captures and binds them to a `Keyframe` when drained, so a vision model knows what happened between frames.
- `FrameHub` shares bounded capture frames. Synchronization follows the declared capture capability; arbitrary cameras are not guaranteed to be strictly synchronized. Remote capture stays on the device node.
- In perception-learning paths, `CausalFusionPipeline` associates triggers, responses, and outcomes with frame references and confidence. Inferred relations still require semantic and evidence checks.
- DuckDB holds sessions, trajectories, skill index, evolution, and plugin state. Device declarations, skill files, episode artifacts, and short-term image caches each have their own home.

## Inbound classification

Platform events are classified before activation. Message and callback events may enter Decide. Signal and lifecycle events are stored or routed without an LLM call by default. Ignored events — self-messages, duplicates, blocked scopes — are explicit outcomes, not silent drops.

{{< source "src/leapflow/platform/normalizer.py" "src/leapflow/platform/event_bus.py" "src/leapflow/domain/events.py" "src/leapflow/monitor/signal_noise.py" "src/leapflow/gateway/event_bridge.py" "src/leapflow/perception/signals.py" "src/leapflow/hardware/vision/frames.py" "src/leapflow/causal/pipeline.py" >}}
