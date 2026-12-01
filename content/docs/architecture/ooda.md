---
title: OODA and Execution Depth
weight: 4
---

One unified loop runs every turn. `AgentEngine` composes six delegate components; it does not accumulate behavior.

## Engine composition

| Component | Concern |
|---|---|
| `PromptAssembler` | Prompt construction, context assembly, PCD plan execution |
| `CalibrationManager` | Budget calibration, prefix commitment, threshold tuning |
| `SkillDispatcher` | Skill matching, teach-mode commands, evolution actions |
| `SessionPersistence` | Session load/save, message persistence, memory prefetch |
| `LearningBridge` | Episode persistence, capability observation, coevolution recording |
| `ToolDispatchEngine` | Tool execution, concurrency, guardrails, catalog management |

Delegate components hold a back-reference to the engine and read state through it. Captured construction-time references go stale when `set_*` injectors replace engine attributes at runtime.

## Structural limits

Files under `engine/` carry an 800-line soft limit; larger files must justify it in their module docstring. Functions carry a 100-line soft limit. The engine root holds orchestrators and focused single-concern helpers; sub-domains live in `recovery/`, `context/`, `task_planning/`, `tools/`, or `session/`.

## Adaptive depth

Depth adapts to task difficulty. Hard tasks earn wider budgets; recursive subagents run isolated OODA frames. `/orient` reports layered orientation and pending re-entries.

Configuration lives in `agent.subagent_full_loop`, `agent.reentry_enabled`, and `agent.calibration_enabled`. Design rationale: [adaptive_depth_ooda.md](https://github.com/modelscope/leapflow/blob/main/docs/design/adaptive_depth_ooda.md).

## Task planning

`engine/task_planning/` holds the task graph, planner, and scheduler. Plans declare effects and scopes; a plan step that would exceed its declared effect is refused rather than silently widened.

## Tool dispatch

`ToolDispatchEngine` executes tool batches under declared `execution_policy`. A failed side-effecting call stops the remaining calls in its batch, decided by the policy rather than a tool-name list. Tool output is sanitized before rendering so tracebacks and JSON survive Markdown intact.

## Engine module map

```
src/leapflow/engine/
├── engine.py                 core orchestrator
├── prompt_assembler.py       calibration.py
├── skill_dispatcher.py       session_persistence.py
├── learning_bridge.py        tool_dispatch_engine.py
├── prompt_cache.py           prefix_commitment.py
├── recovery/                 classification, coordinator, strategies
├── context/                  compression, control, disclosure, focus
├── task_planning/            graph, planner, scheduler
├── tools/                    execution policy, concurrency, guardrails
└── session/                  controller, factory, modes
```

{{< source "src/leapflow/engine/" "docs/design/adaptive_depth_ooda.md" "docs/design/ooda_framework.md" >}}
