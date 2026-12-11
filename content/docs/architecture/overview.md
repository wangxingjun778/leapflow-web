---
title: System Architecture
weight: 1
---

LeapFlow is a signal-driven agent runtime for open-ended digital and physical environments. It connects continuous observation to task-dependent reasoning, governed action, and learning from retained evidence. The architecture separates what was observed, what is declared available, what is authorized, and what has been verified in execution.

## Responsibility map

{{< diagram name="leapflow-system-architecture" wide="true" alt="Layered architecture from signal sources and admission to context, OODA, actions, hardware, and learning." caption="The layers describe responsibilities, not fixed invocation timing. Solid connections indicate the per-turn path; dashed connections indicate deferred learning and feedback." >}}

| Responsibility | Contract |
|---|---|
| Signal sources | Produce typed observations; resource-owning sources register connections and tasks for disposal |
| Admission and normalization | Preserve event semantics while applying privacy, scope, and purpose-specific controls |
| Bus and memory | Coordinate delivery and separate episodic, working, semantic, and narrative retention |
| Context construction | Select sufficient tools, history, and evidence while preserving a byte-stable prompt prefix |
| Decision and action | Use one execution loop with structured recovery and declared execution policies |
| Hardware | Separate device descriptions, node routing, and execution-side enforcement |
| Learning and evolution | Retain evidence, revise knowledge, resolve requirements, and govern necessary changes |
| Presentation | Report the named session's state; add no parallel decision or approval path |

## Three processing paths

**Turn execution** assembles context, invokes the model, dispatches tools, and delivers output under turn and token budgets. Stable prompt segments must remain byte-identical within a committed task; retrieval and model responses need not be deterministic.

**Deferred learning** evaluates retained session windows, historical demonstrations, and capability observations. Teacher evaluation and lifecycle cleanup normally run outside online execution. Auxiliary recording or telemetry failures must not invalidate a completed turn.

**Execution governance** evaluates risk, approval, trust, and applicable permits before action dispatch. Approval can suspend dispatch, but neither approval nor retrospective learning participates in servo control.

## Deployment configurations

| Configuration | Ownership boundary |
|---|---|
| In-process TUI | One interactive process composes the engine and its dependencies |
| Daemon with multiple TUIs | Each session owns an engine; workspace and client identity remain isolated |
| Host with hardware nodes | The host governs plans; nodes own device I/O, local feedback, and execution rechecks |
| Standalone edge runtime | Local skills use the same contracts with the capabilities installed on that node |
| LeapBoard and LeapSpace | Presentation and sandbox assessment use existing runtime interfaces rather than a separate control plane |

Local hardware is the single-node case, not a different safety architecture. Cross-node communication does not set the device's control rate or prove that a disconnected device has stopped.

## Scope and limitations

This is a structural account, not an empirical performance result. Availability depends on the live catalog, configuration, credentials, dependencies, and device conditions. A conforming interface or an architecture diagram cannot establish observed effectiveness, prefix stability, or physical qualification.

Continue with [Signals](../signals/), [Context](../context/), [OODA](../ooda/), and [Hardware protocols](../../hardware/protocols/).
