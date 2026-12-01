---
title: System Overview
weight: 1
---

LeapFlow stands for **Learning and Evolving from Actual Practice**. Its architecture answers one question: how does observed evidence become a safe, useful action, and how does the outcome compound into skills, knowledge, and trust?

{{< diagram name="system" alt="Sources enter typed admission, feed context and the session OODA engine, act through governed surfaces, and return outcome evidence." caption="Responsibility map of the LeapFlow runtime. Stages are boundaries, not a universal sequential call chain." >}}

## Design principles in practice

| Principle | What it constrains |
|---|---|
| Everything is a signal | Every source — IM, OS events, clipboard, web, cameras, arms, instruments — is normalized, gated, and deduplicated through one entry before it can reach the loop |
| Context pipeline as core | Signal → Filter (SNR) → Compress (intent-preserving) → Store (multi-layer) → Retrieve (goal-dependent) → Decide |
| Everything is a plugin | Tools, providers, adapters, signal sources, transports, and vision processors arrive behind `runtime_checkable` Protocols with one lifecycle |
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
| Learning and evolution | `analysis/`, `signal_fusion/`, `learning/`, `skills/curator.py`, `world_model/`, `evolution/` | Distillation, verdicts, trust accrual, governed evolution |
| Presentation and operations | `cli/`, `daemon/`, `dashboard/`, `monitor/` | TUI, leapd, LeapBoard, health |

## Three nested loops

| Loop | Scope | Example |
|---|---|---|
| Decision | Per turn | Depth adapts to task difficulty; bounded frames compose |
| Learning | Per outcome | World-model verdicts, skill distillation, trust accrual |
| Evolution | Per environment delta | Typed capability requirements resolved before acquisition |

These loops are conceptual scopes. They do not assert fixed frequencies or that every event traverses all of them.

## Process boundaries

| Boundary | Owner | Notes |
|---|---|---|
| TUI client | User terminal | May run in a separate process from the engine |
| `leapd` | Profile-owned daemon | Hosts per-session engines; shared by multiple clients |
| LHP node | `leap hw serve` | Owns devices, skills, leases, vendor SDKs |
| Plugin sandbox | Subprocess JSON-RPC | Untrusted Python plugins |
| Device firmware | System-1 | Servo loops never cross the fabric |

{{< source "AGENTS.md" "src/leapflow/engine/engine.py" "src/leapflow/daemon/" >}}
