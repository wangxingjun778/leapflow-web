---
title: Signals and Purpose-Based Routing
weight: 2
---

Unified signals mean shared event semantics, not a single representation for every payload. `SystemEvent` indexes source, type, observation time, and priority. Interaction records, images, and device readings retain independent domain ownership.

{{< diagram name="leapflow-signal-model" wide="true" alt="Shared event metadata links interaction records, images, and device readings without merging their payloads." caption="Event metadata provides a common index. Modality payloads preserve units, quality, image planes, and their own lifecycles." >}}

## Collection and ownership

| Source | Lifecycle |
|---|---|
| Stateless transform | Maps an event and payload into an interaction signal; owns no subscription |
| Active source | Registers connections and background work in an `EffectScope`, released in reverse order |
| Collaboration platform | Normalizes vendor events in adapters and keeps SDKs and wire formats outside gateway core |
| Physical device | Acquires frames and readings in the device-owning process; loads vendor SDKs lazily |
| Human demonstration | Retains observations under recording scope and annotates suspected noise |

## Admission is distinct from activation

{{< diagram name="leapflow-signal-flow" wide="true" alt="Purpose-based routing separates ordinary delivery, decision activation, hardware responses, and private recording." caption="Signals share normalization and privacy boundaries. Their classification determines whether they enter memory, presentation, local response, private recording, or decision-making." >}}

Ordinary bus delivery normalizes events and applies configured privacy admission before memory and subscriber delivery. Memory deduplication and subscriber delivery have different semantics: a subscriber can receive a duplicate that memory does not store again.

`SignalNoiseGate` filters presentation and activation paths by workspace paths, transient files, and bursts. It does not replace the event bus's admission or memory policy.

Hardware events use three purposes:

- `REFLEX`: a local response without model inference.
- `DELIBERATIVE`: conditional decision re-entry when enabled and relevant.
- `RECORD`: retained or displayed evidence without automatically invoking the model.

Private RECORD admission binds profile, workspace, and session. It returns a `RecordAdmission` receipt without broadcasting, entering global memory, or activating a model. Image bytes remain in caller-owned short-lived storage.

## Sampling and temporal association

High-rate raw readings stay in bounded hardware-plane storage. Derived events can enter the cognitive path. `SignalBuffer` associates interactions between frames with the next keyframe; causal fusion can reorder observations and infer trigger–response–outcome relationships within a learning task. An inferred relationship still needs semantic and evidence validation.

Wall-clock time supports cross-source records and audit. Monotonic clocks measure local intervals and staleness; values from separate processes cannot be compared directly. Remote freshness needs explicit age, sequence, or other declared evidence.

See [Context construction](../context/) and [Signal and gateway extensions](../../extending/signals-and-gateways/).
