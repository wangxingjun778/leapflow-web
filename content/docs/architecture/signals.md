---
title: Signal Boundary
weight: 2
---

Signals connect messages, desktop activity, device measurements, and demonstrations to the current task. Admission establishes source, time, scope, and privacy conditions before an observation can influence a decision.

## Shared metadata, distinct evidence

An observation carries source identity, event type, timestamp, and priority. Its content remains appropriate to the domain:

- Messages preserve conversation context and semantic actions.
- Images preserve capture cycles, image planes, and relevant interaction anchors.
- Measurements preserve value, unit, quality, and sequence.
- Device declarations describe representation, rates, and operating bounds.

Wall-clock timestamps support cross-source records. Monotonic time supports local intervals and freshness checks; values from separate processes cannot be directly compared as a shared clock.

## Admission and routing

| Evidence or event | Route | Consequence |
|---|---|---|
| Task-relevant message or callback | Classified decision input | May activate reasoning within its permitted scope |
| Display or monitoring update | Filtered presentation | Can update a view without starting a model call |
| Time-critical hardware condition | Local safety handling | Intervention remains close to the device |
| Private recording observation | Scoped retention | No broadcast, global memory promotion, or automatic reasoning turn |
| Ignored or refused input | Recorded classification outcome | The reason remains distinguishable from an absent event |

Normalization, privacy checks, noise filtering, and deduplication apply at their respective boundaries. A display filter does not determine which raw evidence was captured, and a retained private record does not become a public event.

## Scope and storage

Private records are associated with a profile, workspace, and session. Raw image data remains in its owned evidence store or short-term cache; shared metadata links the observation to the appropriate evidence.

Admitted events can support episodic and working memory, with selected knowledge retained longer. Recording artifacts, skill documents, device declarations, and image caches have separate retention responsibilities.

## Time and visual anchoring

Interaction anchors connect actions such as clicks or application switches to captured frames. Bounded frame sharing preserves capture readiness and health information. Synchronization depends on the declared capture capability; unrelated cameras are not assumed to share a synchronized clock.

Inferred causal relations need semantic and evidence checks. A frame reference can identify an observation without establishing what caused the observed change.

## What to inspect

Before using an observation for a task, confirm its source, scope, age, quality, and coverage. For physical work, use fresh observations that match the current workcell and operation.

See [Observe a Workcell](../../recipes/observe-workcell/) for a read-only workflow and [Signals and Gateways](../../extending/signals-and-gateways/) for adding sources.
