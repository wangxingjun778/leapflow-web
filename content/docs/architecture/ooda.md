---
title: OODA and the Execution Loop
weight: 4
---

Observe → Orient → Decide → Act separates continuous observation from model-driven decisions. Only task-relevant input proceeds to reasoning; action results return as observations.

## Why separate observation from inference?

A desktop or workcell can produce observations faster than a model can use them. Observe acquires and retains signals; Orient interprets them in relation to the task and decides whether reasoning is needed. High-rate raw hardware readings remain near devices. A reasoning–tool–result cycle can operate inside Decide and Act without owning the whole observation lifecycle.

| Phase | Responsibility |
|---|---|
| Observe | Receive admitted signals and action results |
| Orient | Interpret evidence, environment, risk, and task requirements |
| Decide | Select an answer, tool, plan, or request for intervention |
| Act | Dispatch through declared policy and return results to observation |

## One loop, multiple output modes

`OutputSink` separates output transport from execution. `BufferSink` collects a response; `StreamSink` publishes events. RPC or other output relays reuse the same prompt, tool, and recovery semantics. Child agents share the execution model with isolated turn frames and budgets.

Six delegates keep orchestration cohesive:

| Delegate | Responsibility |
|---|---|
| `PromptAssembler` | Context and PCD plans |
| `CalibrationManager` | Budgets, prefix commitment, and tuning |
| `SkillDispatcher` | Skill matching and teaching commands |
| `SessionPersistence` | Loading, saving, and memory prefetch |
| `LearningBridge` | Episodes, observations, and learning records |
| `ToolDispatchEngine` | Catalogs, concurrency, guardrails, and hot reload |

## Feedback at different timescales

{{< diagram name="leapflow-ooda-loops" wide="true" alt="Acquisition, execution, and evolution loops exchange evidence and trust feedback." caption="Nested loops describe responsibilities. Their scheduling depends on configuration and evidence, not a universal fixed rate." >}}

Acquisition interprets demonstrations; execution addresses current tasks; evolution evaluates retained evidence and requirements across attempts. These loops need not all be enabled. An acquisition draft or retrospective judgment does not authorize physical execution.

See [Adaptive deliberation](../adaptive-depth/), [Recovery](../safety/), and [Learning and evolution](../evolution/).
