---
title: OODA and Execution Depth
weight: 4
---

LeapFlow progresses through a task using Observe, Orient, Decide, and Act. Each turn combines available evidence with the task's constraints, selects an appropriate response, and retains the outcome for subsequent decisions.

## The execution cycle

| Stage | Question | Result |
|---|---|---|
| Observe | What evidence is available within the task's scope? | Admitted messages, observations, and previous outcomes |
| Orient | What matters to the goal, and what remains uncertain? | Relevant context, constraints, and candidate capabilities |
| Decide | What is the next justified step? | An answer, plan, action request, or clarification |
| Act | Can that step execute within its declared bounds? | A governed action and an observed result |

A turn can end with a clarification, refusal, or bounded halt. These are valid outcomes when evidence, permissions, or services do not support continued execution.

## Adaptive execution depth

Task difficulty influences context selection, reasoning budgets, and planning depth. A multi-step task may use isolated subagent work and return its findings to the active task. Delegation preserves the relevant scope and action constraints.

Use `/orient` to inspect current orientation and pending task re-entry. Configuration options include `agent.subagent_full_loop`, `agent.reentry_enabled`, and `agent.calibration_enabled`; inspect installed field descriptions before changing them.

## Plans and tools

Plans identify steps, dependencies, and declared effects. A step that exceeds its permitted scope requires a revised plan or intervention. Tool calls execute under their declared policy, including concurrency and side-effect constraints.

A failed side-effecting call stops the remaining calls in its batch. Subsequent recovery must establish whether the earlier effect occurred before replaying an action. See [Approval and Recovery](../safety/).

## Inspect and control a task

```text
/status
/orient
/usage
```

Task controls and recording controls have separate purposes. Use the [TUI Guide](../../guide/tui/) for queueing, pause, cancellation, and attachment, and the [Skills Guide](../../guide/skills/) for demonstration recording.

## Execution and learning

The current task loop acts on execution-time evidence. Retrospective evaluation examines a retained attempt afterward. Capability evolution addresses a validated unmet need through a separate governed workflow. These wider feedback windows do not prescribe an extra execution loop for every turn.

See [Learning and Evolution](../evolution/) for the relationship between attempts, retained knowledge, and reviewed changes.

## Design background

- [The Adaptive Learning Loop](../ooda-framework/) explains nested acquisition, execution, and evolution loops and context-learning attention.
- [Adaptive-Depth Execution](../adaptive-depth/) details bounded frames, cache stability, persistent orientation, and staged re-entry.
- [Workflow Copilot Design](../workflow-copilot/) describes the preview prediction cascade and its pending display layer.
