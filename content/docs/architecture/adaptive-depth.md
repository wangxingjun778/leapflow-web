---
title: Adaptive Deliberation
weight: 8
---

Deliberation depth should follow task difficulty, risk, available evidence, and remaining budget. More reasoning is not inherently safer or more effective. The runtime retains one execution model while adjusting context, planning, and delegation.

## Bounded turn frames

An `AgentLoopFrame` isolates budget, recovery, context governance, prefix commitment, and usage for a top-level turn or child agent. Delegation can investigate a scoped subtask; it must preserve workspace, evidence, and action constraints. Child work does not obtain additional authority.

## Orientation and re-entry

Orientation relates current observations to the task. A new relevant signal can justify re-entry when that mechanism is enabled; record-only events and unrelated bursts should not start a model invocation. A terminal failure, cancellation, or refusal ends the current turn with an actionable next step.

```text
/status
/orient
/usage
```

Inspect installed descriptions of `agent.subagent_full_loop`, `agent.reentry_enabled`, and `agent.calibration_enabled` before changing them. A configuration switch enables a mechanism, not evidence that a deeper plan is needed.

## Context and cache interaction

Changing posture, tools, or recovery structure can break a frozen prefix-enforcement snapshot. Task commitment remains monotonic; stable context can re-establish enforcement. Changes in disclosure must respect frozen summaries and the static prompt anchors.

## Evaluation

Compare task outcomes, information coverage, latency, token costs, recovery decisions, and approval burden. A shorter answer or a larger reasoning budget does not establish better decisions. Physical limits and execution consent remain independent of deliberation depth.

See [PCD](../context/), [Recovery](../safety/), and [TUI task control](../../guide/tui/).
