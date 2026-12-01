---
title: Approval and Recovery
weight: 5
---

Two mechanisms bound what a turn can do: approval decides whether an action may start, and recovery decides what happens when it fails.

## Approval

| Action | Behavior |
|---|---|
| Safe shell (`ls`, `git status`) | Auto-execute |
| Dangerous shell (`sudo`, `rm -r`) | Approval prompt; "always" applies for the session |
| Destructive (`rm -rf /`, `mkfs`) | Always blocked |
| File writes to safe types | Auto-approve |
| Hardware actuation | Approval-gated; `hw_estop` is always allowed |
| Plugin mutations (`plugin_reload`, `plugin_disable`, `plugin_generate`) | High-risk approval; no permanent grants |
| MCP tools | Default `mutating_only`: every tool lacking `readOnlyHint` is assessed |

A grant binds to exactly what was consented — session, workcell, version, cap — and never outlives that scope. Every terminal state (halt, refusal, cancel) tells the user what happened and what to do next.

## Single recovery decision point

All loop errors — LLM, tool, system, security — enter one `RecoveryCoordinator`. The pipeline is always `FailureEnvelope` → `RecoveryDecision` → `StrategyOutcome`. No parallel decision paths.

## Classification

Failures are classified by type first. `AttributeError`, `TypeError`, `NameError`, `KeyError`, `IndexError`, `ImportError`, `AssertionError`, and `NotImplementedError` mean LeapFlow has a bug and land in non-recoverable `internal_defect` before the provider taxonomy is consulted. Provider classification matches on message text, which is why an `except` around a provider call must wrap only that call; usage recording, calibration, and capability learning belong outside it.

## Side-effect gating

`SideEffectState` gates recovery at two levels. Within a tool batch, a failed side-effecting call stops the batch. In the coordinator, any state other than `NONE` blocks replaying actions (retry, transform-and-retry, failover) and yields a checkpointed halt carrying an `InteractionRequest`. `UNKNOWN` blocks because it is both the classifier's fallback and the state assigned to `external_side_effect`.

A failed call whose effect may have landed carries that verdict so the next turn verifies before repeating. Idempotent mutations are exempt.

## Budget

Turn-level deadlines, per-category limits, and a global recovery budget prevent infinite loops. Exhaustion produces a clean halt or escalation.

## Strategies

Recovery strategies implement a `RecoveryStrategy` Protocol (`can_apply` + `decide`), register by priority, and compose without modifying the coordinator.

## Evidence

Every recovery entry point logs the exception with `exc_info`, and the audit sink is constructed with the profile layout's audit path. A halt carries an `InteractionRequest` naming the failure and next step; the raw `reason` is for the audit log.

{{< source "src/leapflow/engine/recovery/" "src/leapflow/security/" "src/leapflow/domain/" >}}
