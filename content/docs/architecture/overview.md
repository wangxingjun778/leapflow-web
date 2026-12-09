---
title: System Overview
weight: 1
---

LeapFlow stands for **Learning and Evolving from Actual Practice**. Its architecture answers one question: how does observed evidence become a safe, useful action, and how does the outcome compound into skills, knowledge, and trust?

{{< diagram name="system" alt="Sources enter typed admission, feed context and the session OODA engine, act through governed surfaces, and return outcome evidence." caption="Responsibility map of the LeapFlow runtime. Stages are boundaries, not a universal sequential call chain." >}}

## Design principles in practice

| Principle | What it constrains |
|---|---|
| Everything is a signal | Virtual, physical, and human sources share typed admission; classification routes observations to memory, display, conditional decisions, or private records |
| Context pipeline as core | Signal → Filter (SNR) → Compress (intent-preserving) → Store (multi-layer) → Retrieve (goal-dependent) → Decide |
| Everything is a plugin | Capabilities arrive through declared interfaces, registration, and lifecycle management; most extension contracts are `runtime_checkable` Protocols, while the LLM call base remains an ABC |
| Progressive trust | Autonomy is earned per plugin through observed success and lost the same way |
| Environment–harness co-evolution | An environment change is a hypothesis; only a typed, task-relevant delta that survives validation may produce a governed requirement |
| Generalize, never special-case | Behavior derives from declared data and live measurement, not names, device ids, or magic numbers |

## Layered responsibilities

| Layer | Modules | Responsibility |
|---|---|---|
| Sources | `perception/`, `gateway/connectors/`, `hardware/drivers/`, `recording/`, `robot/` | Capture virtual, physical, and human signals with fidelity preserved |
| Admission and normalization | `platform/normalizer.py`, `platform/event_bus.py`, `gateway/event_bridge.py`, `privacy/` | Typed events, priority, privacy gating, deduplication |
| Bus and state | `platform/event_bus.py`, `memory/`, `storage/` (DuckDB) | Publish/subscribe, memory promotion, structured persistence |
| Context pipeline | `engine/context/`, `engine/prompt_assembler.py`, `engine/prompt_cache.py` | Smallest sufficient disclosure; byte-stable cache prefix |
| OODA engine | `engine/engine.py` with six delegates, `engine/recovery/`, `engine/tools/` | The single execution loop, recovery, approval |
| Action surfaces | `tools/`, `skills/`, `plugins/`, `gateway/router.py`, `hardware/tools.py` | Tools, skills, plugins, outbound IM, hardware actions |
| Hardware plane | `hardware/` | Declarations, execution, governance, cross-node transport |
| Learning and evolution | `analysis/`, `signal_fusion/`, `learning/`, `world_model/`, `evolution/`, `plugins/adaptive_loop.py` | Demonstration understanding and drafts, retrospective evaluation, live capability resolution, and effect verification |
| Presentation and operations | `cli/`, `daemon/`, `dashboard/`, `monitor/` | TUI, leapd, LeapBoard, health |

## Acquisition, execution, and evolution

The wiki describes nested OODA responsibilities for skill acquisition, skill execution, and evolution. The per-turn engine remains one execution loop; these wider feedback scopes have their own triggers and lifecycles.

| Responsibility | Evidence and result |
|---|---|
| Skill acquisition | Scoped demonstrations and finite media imports produce assessed knowledge and candidate skills |
| Skill execution | Intent, maturity, risk, and current environment inform governed use; recorded outcomes support later evaluation |
| Evolution | Trajectories, environment deltas, and tool failures support typed requirements; resolution precedes governed acquisition |

The [Learn & Evolve chains](../evolution/) connect demonstration learning, execution feedback, and capability evolution. Scheduling follows configuration, evidence, and governance; there is no implied fixed frequency or universal sequential call chain.

### Physical RSI infrastructure

Physical Recursive Self-Improvement names the infrastructure goal: a decision loop, governed hardware access, recorded physical evidence, and traceable capability adjustments. The runtime supplies mechanisms for this feedback. Actual improvement, latency, transfer between tasks, and autonomy must be measured for each task and device configuration.

## Process boundaries

| Boundary | Owner | Notes |
|---|---|---|
| TUI client | User terminal | May run in a separate process from the engine |
| `leapd` | Profile-owned daemon | Hosts per-session engines; shared by multiple clients |
| LHP node | `leap hw serve` | Owns devices, skills, leases, vendor SDKs |
| Plugin sandbox | Subprocess JSON-RPC | Untrusted Python plugins |
| Device firmware | System-1 | Servo loops never cross the fabric |

{{< source "src/leapflow/engine/engine.py" "src/leapflow/daemon/" "src/leapflow/platform/event_bus.py" "src/leapflow/learning/media_import.py" "src/leapflow/evolution/" "src/leapflow/llm/base.py" >}}
