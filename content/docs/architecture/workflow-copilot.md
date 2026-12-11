---
title: Workflow Copilot
weight: 10
---

Workflow prediction is an advisory interpretation of recent activity. It can suggest a likely continuation, but does not establish user intent or authorize a tool action. Treat this surface as a preview rather than a production performance claim.

## Evidence and suggestions

Recent admitted interactions can be compared with known skill patterns. A cheap lookup or statistical estimate can precede more expensive semantic reasoning. Escalation should depend on evidence and a finite budget, not an unconditional model call.

| Input | Limitation |
|---|---|
| Recent interaction sequence | May contain exploration, corrections, or unrelated activity |
| Known skill pattern | Similarity does not establish current intent |
| Environment context | Historical context can be stale |
| Predicted continuation | A recommendation, not an executable approval |

## Product boundary

Prediction and display are separate capabilities. Inspect the installed release for available configuration and UI support; do not infer availability from an architectural description. Suggestions must preserve session isolation, remain dismissible, and never interfere with draft input or an active approval.

A proposed continuation enters ordinary task control and tool governance if the user chooses it. It does not bypass signal admission, recovery, or device constraints.

See [Signals](../signals/), [Skills](../../guide/skills/), and [Feature availability](../../reference/implementation-status/).
