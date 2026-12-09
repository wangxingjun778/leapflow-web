---
title: Lifecycle and Trust
weight: 2
---

A plugin has an enabled state, an operational lifecycle, and a reliability history. These answer different questions: whether the capability is exposed, whether its current instance is running, and what evidence supports trust in its behavior.

## Operational lifecycle

```text
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
              ↓
            FAILED
```

Loading may fail and require a retry. Disabling or unloading releases owned resources and removes the relevant tools. Reload replaces the operational instance without letting stale state replace an in-flight handler.

Declare cleanup for background tasks, subscriptions, and connections. A resource that survives unload can continue observing or acting outside the expected lifecycle.

## Progressive trust

| Level | Default promotion evidence |
|---|---|
| `DRAFT` | New or unproven plugin |
| `CANDIDATE` | 5 consecutive successes |
| `VERIFIED` | 20 consecutive successes |
| `PRODUCTION` | 50 consecutive successes |

Three consecutive failures cause demotion under the default thresholds. A software defect freezes the affected plugin until an explicit reset returns it to `DRAFT` with cleared counters. Success alone cannot restore a frozen plugin.

Trust history is retained per plugin within the profile. Disabling a plugin does not erase that history. Skill maturity, hardware-channel trust, and operational state remain independent.

## Inspect and manage a plugin

```text
/plugin
/plugin status PLUGIN_ID
/plugin plan PLUGIN_ID
```

Inspect the available command help before a mutation. Management changes require daemon mode and high-risk approval; a permanent grant does not cover them.

| Action | Behavior |
|---|---|
| Install, rollback, disable, enable, or remove | Governed management mutation |
| Reload | An eligible `PRODUCTION` plugin has a specific approval exemption |
| User-invoked generation | Reviewed generation workflow; installs at `DRAFT` |
| Agent-requested generation | Applicable content approval and enabled generation service |

A read-only status result does not enable a plugin or grant execution authority. Removing a plugin changes availability; check whether active tasks depend on it first.

## Demand-driven admission

With `agent.admission_policy: demand_driven`, registration exposes discovery before every tool becomes callable. `tool_search` and `tool_describe` can identify and disclose the exact interface needed for the current turn. A session retains disclosure for tools it has used.

An unloaded capability returns an unavailable result. Discovery and schema activation do not bypass approval, trust, or input validation.

## Physical consent is separate

A reliable plugin can still request an irreversible action or a skill with consent required on each run. Review workcell state, operation-specific calibration, hardware-channel policy, and applicable permits independently.

See [Approval and Recovery](../../architecture/safety/) and [Workcells](../../hardware/workcells/) for action boundaries, and [Validation and Change Management](../../reference/development/) before rollout.
