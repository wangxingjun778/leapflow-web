---
title: Governed Capability Evolution
weight: 7
---

An environmental change is an observable hypothesis, not permission to modify the runtime. Changes in application affordances, available devices, and installed capabilities must be related to the active task before they become requirements.

## Resolution before acquisition

A typed requirement preserves capability constraints and redacted provenance. Live resolution checks the current catalog before proposing code. A satisfied requirement produces an explicit no-op; another installed capability can support rebinding. Only an applicable unmet requirement advances to governed acquisition.

This ordering prevents an observed change or repeated tool failure from producing duplicate capabilities. Human decisions, credentials, or policy restrictions support escalation rather than autonomous mutation.

## Mutation and lifecycle

A proposal identifies evidence, expected capability, affected artifact, policy, and validation. Approval does not replace compatibility or behavior checks. Authorized mutations use the plugin lifecycle, record catalog changes, and preserve rollback information. New candidates start at DRAFT.

Unselected proposals must expire, resolve, or remain with a reason. Connections, registrations, and background work must be disposed with their owning plugin. Deferred sweeps can verify effects, quarantine failing candidates, and clean up artifacts without creating a second mutation path.

## Three levels of validation

| Level | Supported conclusion | Not established |
|---|---|---|
| Interface conformance | The candidate implements the required contract | Task effectiveness |
| Declared fitness | Metadata and constraints match the requirement | Successful execution |
| Observed effect | Retained outcomes support the expected effect | General reliability across untested tasks |

Retiring an observation can establish a declaration-level resolution without proving effectiveness. Live trust is reported separately from historical trust at the time of a decision.

## Durable causality

The evolution ledger links observations, task requirements, catalog resolution, policy, approval, mutation, validation, and effects. It retains no-op, refusal, failed validation, quarantine, and unverified branches. A dashboard must explain why no change occurred as well as why a change did occur.

| Record | Meaning |
|---|---|
| `EvolutionTrace` | An atomic fact in the causal process |
| `EvolutionEpisode` | A readable history assembled from related traces |
| COMMITTED / OPEN / ABORTED | A conclusion exists, work continues, or no follow-up arrived within retention |
| RESOLVED / REOPENED / STILL_OPEN / NOT_APPLICABLE | Closure state of the linked requirement observation |

## Enabling and inspecting

Structural evolution is off by default. Enabling it permits the governed proposal path, not unattended mutation:

```bash
leap config set evolution.enabled true
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

In the TUI, `/plugin plan` inspects capability decisions. Inspect requirements, selected tools, validation, approval, and actual effects together. Session evaluation and knowledge retention are distinct from permission to change the capability set.

See [Learning and evolution](../evolution/) and [Plugin lifecycle](../../extending/lifecycle/).
