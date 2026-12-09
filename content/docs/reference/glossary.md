---
title: Glossary
weight: 6
---

These definitions describe LeapFlow's public workflows. Related concepts are grouped so that evidence, permissions, and operational state remain distinguishable.

## Observation and reasoning

| Term | Meaning |
|---|---|
| **Signal** | A typed observation with source, time, and scope, admitted before it influences a decision |
| **OODA** | Observe, Orient, Decide, and Act: the execution cycle for the current task |
| **Progressive Context Disclosure** | Selection of relevant instructions, tools, and evidence within a model call's budget |
| **Working memory** | Task-relevant retained material subject to token and retrieval limits |
| **Stable prefix** | Compatible prompt content that can be reused through provider caching |
| **Volatile context** | Current observations and retrieved information that vary between turns |
| **Freshness** | Whether an observation is recent enough for the intended operation |
| **Evidence scope** | The profile, workspace, session, resources, and consent associated with retained observations |

## Learning and adaptation

| Term | Meaning |
|---|---|
| **Learn & Evolve** | Demonstration learning, execution feedback, and governed capability evolution |
| **Demonstration learning** | Extraction of a supported procedure from scoped live practice or existing media |
| **Skill** | A reusable procedure with a goal, conditions, steps, evidence, and maturity |
| **Draft** | A reviewable candidate that may retain uncertainty; creation does not authorize execution |
| **Task artifact** | Structured intent, subtasks, conditions, and evidence in `task.json`, associated with `SKILL.md` |
| **Episode** | A recorded attempt with available observations, actions, and outcomes |
| **Retrospective teacher** | Model-based evaluation of a retained attempt, producing judgments and improvement advice |
| **Revision proposal** | A reviewable contribution bound to the target document's version |
| **Capability requirement** | An operation needed by a validated task, with relevant constraints |
| **Live resolution** | Checking the current capability catalog before proposing an acquisition |
| **Causal record** | The relationship between evidence, decisions, actual changes, and subsequent effects |
| **No-op** | A recorded outcome in which no new procedure or capability change is required |
| **Validation levels** | Interface conformance, declared suitability, and observed effectiveness, reported separately |
| **Physical Recursive Self-Improvement** | A research goal of improving physical-task behavior through repeated practice; progress requires empirical evaluation |

## Governance and lifecycle

| Term | Meaning |
|---|---|
| **Approval** | Consent for a specific action, scope, parameters, and limits |
| **Side effect** | A change to files, services, messages, or physical state caused by an action |
| **Uncertain effect** | An action may have completed despite missing or failed feedback; verification is needed before replay |
| **Recovery** | Bounded response to a failure, accounting for its category and known effects |
| **Plugin** | An extension that supplies a declared capability through runtime discovery and lifecycle management |
| **Operational lifecycle** | Loading, active use, failure, unloading, and disposal of an extension instance |
| **Progressive trust** | Per-plugin reliability levels: `DRAFT`, `CANDIDATE`, `VERIFIED`, and `PRODUCTION` |
| **Frozen trust** | A software-defect state requiring explicit reset and renewed probation |
| **Demand-driven admission** | Exact tool schemas are disclosed and activated as the task needs them |

## Hardware

| Term | Meaning |
|---|---|
| **HCP** | Hardware Context Protocol: device declarations and the open, close, read, write, probe, and halt interface |
| **LHP** | LeapFlow Hardware Protocol: discovery, request routing, bounded observations, and status between host and node |
| **Device declaration** | Human-authored channels, units, operating limits, interlocks, and transport settings |
| **Workcell** | The devices, roles, coordinate frames, and policies that define a physical workflow |
| **Node skill** | A procedure planned and executed on the device-owning node under applicable local checks |
| **Plan digest** | A hash binding approval to the exact plan being executed |
| **Permit** | Signed, single-use authorization with scope and expiry limits, required by the default write mode |
| **Lease and deadman** | Node-local ownership that expires without the required heartbeat |
| **Write mode** | `permit_required`, `observe_only`, or the explicitly selected `trusted_v1` compatibility mode |
| **Commissioning** | A controlled, approved first write to a verified device |
| **Calibration** | Measured relationships and operating regions needed for a physical operation |
| **Hardware-channel trust** | Reliability and policy state for a specific device channel, independent of plugin trust |

## User surfaces

| Term | Meaning |
|---|---|
| **Profile** | Configuration, credentials, storage, and runtime resources for a selected user context |
| **Workspace** | The project or resource boundary associated with a task |
| **Session** | A conversation identity bound to its originating workspace |
| **`leapd`** | Profile-owned daemon shared by isolated conversation clients |
| **LeapBoard** | Session analysis, observation health, and device inspection interface |
| **Gateway** | A conversation integration with platform-specific authentication and common governance |
| **Specialist** | A separately served model that supplies bounded, read-only advice or perception |
| **LeapSpace** | An optional sandboxed app environment for task evaluation |
