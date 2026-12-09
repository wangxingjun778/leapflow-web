---
title: Glossary
weight: 6
---

Terms are defined as the code uses them. Where a term has a loose everyday meaning, the LeapFlow meaning is narrower.

## Core

| Term | Meaning |
|---|---|
| **OODA loop** | Observe → Orient → Decide → Act; the engine's single execution loop. |
| **Signal** | A typed, normalized observation from any virtual or physical source after gating and deduplication. Only signals may feed the loop or compound into knowledge. |
| **PCD** | Progressive Context Disclosure: each LLM call receives the smallest sufficient `PromptAssemblyPlan` and upgrades only on observable signals. |
| **PromptAssemblyPlan** | The per-call decision of which tools, memory, history, reasoning, and risk content to include. |
| **Stable prefix** | The byte-stable part of the prompt (static system body, tool catalog, frozen summaries) that the provider caches across turns. |
| **Volatile context** | Per-turn content injected as a separate `_volatile_context: True` system message so it never enters the stable prefix. |
| **Frozen summary** | A compressed segment marked `_compressed_summary: True` that becomes part of the append-only prefix. |
| **Commitment** | `UNCOMMITTED` → `COMMITTED` within a task; once committed, disclosure level, tool set, and system prompt hash are enforced until a structural disruption revokes enforcement. |
| **Skill** | A distilled, reusable procedure learned from practice, matched by trigger and executed as a tool. |
| **Teach mode** | Recording a demonstration and distilling it into a skill; `/teach ...` namespace. |
| **Episode** | One recorded attempt (signals, actions, outcome) available for learning and datasets. |
| **Physical RSI** | Physical Recursive Self-Improvement: an embodied agent that improves its own ability to act in the physical world from its own practice. A destination LeapFlow builds infrastructure toward — signals, a governed hardware path, recorded episodes, distilled skills, earned trust, and a causal record — not a claim about the current runtime. |

## Recovery and safety

| Term | Meaning |
|---|---|
| **FailureEnvelope** | The typed failure record: source, category, recoverability, side-effect state. |
| **RecoveryDecision / StrategyOutcome** | What the `RecoveryCoordinator` decides and what the applied strategy reported. |
| **internal_defect** | A LeapFlow bug, classified by exception type; non-recoverable, freezes plugin trust. |
| **SideEffectState** | `NONE`, `UNKNOWN`, `PARTIAL`, `COMMITTED`; anything but `NONE` blocks replaying actions. |
| **InteractionRequest** | The actionable next step attached to every halt, refusal, or cancel. |
| **RiskLevel** | Risk class of an action; plugin management is forced to `HIGH` with no permanent grants. |
| **ApprovalGate** | The component that asks the user; a grant is bound to exactly what was consented. |

## Plugins

| Term | Meaning |
|---|---|
| **Plugin** | Any implementation of an extension Protocol: tools, providers, adapters, sources, transports. |
| **PluginFiber** | Per-plugin runtime state machine (`PENDING → ACTIVE → DISPOSED`) owning an `EffectScope`. |
| **EffectScope** | LIFO cleanup collector; resources registered on it are released on dispose. |
| **Generation** | Monotonic fiber version; caches key on it to survive reloads. |
| **Progressive Trust** | `DRAFT → CANDIDATE → VERIFIED → PRODUCTION` by consecutive successes; demotion on failures; internal-defect freeze until explicit reset and renewed probation. |
| **Demand-driven admission** | Registration does not make a tool callable; `tool_describe` activates the exact schema within a turn. |
| **ScopedRegistry** | Registry wrapper binding fibers to plugins so dispose equals unregister. |

## Hardware

| Term | Meaning |
|---|---|
| **HCP** | Hardware Context Protocol: the per-device contract — declarative `context.py`, executable `transport.py` (`open`, `close`, `read`, `write`, `probe`, `halt`). |
| **LHP** | LeapFlow Hardware Protocol: JSON Lines data plane between host and node (`hardware/lhp/`). |
| **hc.v1** | The device declaration schema; a human-authored asset under `<profile>/hardware/devices/`. |
| **Workcell** | A YAML declaration of the devices, frames, and policies that form one manipulation cell. |
| **Node skill** | A `NodeSkill`: `plan` (pure) → `execute` (under permit). System-1.5. |
| **Plan digest** | Hash binding an approval to exactly one `SkillPlan`. |
| **Permit** | Ed25519-signed, single-use, TTL-limited authorization bound to a request or run digest. |
| **Lease / deadman** | Node-local control session that expires without heartbeat. |
| **Write mode** | `permit_required` (default), `observe_only`, `trusted_v1` (labelled downgrades). |
| **Commissioning** | The controlled first write to a device that establishes trust in its declaration. |
| **LeapCalib** | Calibration framework (`calib.*` skills and `leap-calib` CLI) for cameras, grippers, and workcell frames. |
| **Frame** | A calibrated coordinate frame or an image frame, per context; `FrameTransport` and `FrameStore` refer to images. |
| **System-2 / 1.5 / 1** | LLM planning / node skills / firmware servo loops. |

## Processes and surfaces

| Term | Meaning |
|---|---|
| **leapd** | The profile-owned daemon hosting per-session engines; shared by multiple clients. |
| **Session** | A client's own conversation identity, bound to the workspace of its first request. |
| **LeapBoard** | The session analysis and device board (`leap board`, `/board`). |
| **Gateway** | The signal boundary for IM and platform integrations; core is platform-neutral. |
| **BackendEvent** | Raw inbound platform event before normalization and classification. |
| **ExecutionBackend / BackendEventSource** | Short-lived action execution vs. long-running observation; separate objects. |
| **Evolution** | Governed capability changes from validated, task-relevant requirements, resolved against the live catalog first; structural evolution is disabled by default. |
| **LeapSpace** | Optional sandboxed app environment and evaluation harness. |

## Learning and evolution

| Term | Meaning |
|---|---|
| **Learn & Evolve** | Three evidence-driven responsibility chains: demonstration learning, execution feedback, and capability evolution. |
| **`learn_from_media`** | Finite import of existing demonstrations for understanding, assessment, advisory alignment, and conditional draft publication; no physical execution. |
| **`OwnedMediaEvidence`** | Privately admitted media and an immutable manifest; a digest identifies evidence without granting access. |
| **`TaskSpec` / `task.json`** | Canonical task intent, subtasks, conditions, evidence, and unresolved requirements, digest-bound to the associated `SKILL.md`. |
| **`PhysicalEpisode`** | A retained physical attempt summary with state, trajectory, verdict, and evidence references; distinct from raw dataset exports. |
| **Durable teacher** | A worker that evaluates a sealed session event window retrospectively and retains knowledge, revision advice, and acquisition hypotheses. |
| **`AdaptationVerdict`** | `absorb`, `rebind`, `acquire`, or `escalate`; each may carry knowledge, while acquisition requires further governance. |
| **`EvolutionIntent` / `EvolutionTrace`** | An acquisition hypothesis versus an atomic record of what occurred. |
| **Validation levels** | `CONFORMANCE` (interface), `DECLARED_FITNESS` (requirement match), and `OBSERVED_EFFECT` (measured or observed effectiveness) are reported separately. |
| **Deferred sweep** | Session-boundary verification, governance, proposal expiry, and artifact reclamation; separate from the online execution path. |

{{< source "src/leapflow/hardware/" "src/leapflow/plugins/" "src/leapflow/engine/" "src/leapflow/domain/task.py" "src/leapflow/domain/evolution_trace.py" "src/leapflow/evolution/teacher_worker.py" "src/leapflow/learning/" >}}
