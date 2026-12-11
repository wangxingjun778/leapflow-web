---
title: Lifecycle and Trust
weight: 2
---

A plugin has an enabled state, an operational lifecycle, and a reliability history. These answer different questions: whether the capability is exposed, whether its current instance is running, and what evidence supports trust in its behavior.

For the complete state tables, governance matrix, incident playbooks, persistence model, and enforcement summary, see the [Plugin Lifecycle Specification](../plugin-lifecycle/).

## Operational lifecycle

```text
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
              ↓       ↑
            FAILED → LOADING

PENDING → DRAFT → ACTIVE  (isolated candidate promotion)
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
| Agent-requested generation | Enabled generation service and applicable workflow policy; generation and installation have distinct outcomes |

Review the installed command help for generation behavior. Installation approval binds the exact artifact; changed source cannot reuse that grant.

A read-only status result does not enable a plugin or grant execution authority. Removing a plugin changes availability; check whether active tasks depend on it first.

## Demand-driven admission

With `agent.admission_policy: demand_driven`, registration exposes discovery before every tool becomes callable. `tool_search` and `tool_describe` can identify and disclose the exact interface needed for the current turn. A session retains disclosure for tools it has used.

An unloaded capability returns an unavailable result. Discovery and schema activation do not bypass approval, trust, or input validation.

## Physical consent is separate

A reliable plugin can still request an irreversible action or a skill with consent required on each run. Review workcell state, operation-specific calibration, hardware-channel policy, and applicable permits independently.

See [Approval and Recovery](../../architecture/safety/) and [Workcells](../../hardware/workcells/) for action boundaries, and [Validation and Change Management](../../reference/development/) before rollout.

## Three independent state axes

| Axis | Answers | Examples |
|---|---|---|
| Runtime fiber | Is this instance loaded and able to publish handlers? | `PENDING`, `DRAFT`, `LOADING`, `ACTIVE`, `FAILED`, `UNLOADING`, `DISPOSED` |
| Progressive trust | What observed reliability evidence supports this plugin? | `DRAFT`, `CANDIDATE`, `VERIFIED`, `PRODUCTION`, frozen |
| Operational configuration | Should the installed capability be admitted? | Enabled, disabled, removed |

A `DRAFT` fiber and `DRAFT` trust are not the same state. An isolated candidate has no live handlers before promotion. An active instance can still be unproven, and a previously trusted plugin can be disabled. Dependencies can keep an instance in `LOADING`; failure is observable and retryable only through its owning lifecycle.

`EffectScope` owns resource disposal: child scopes first, effects in reverse registration order, idempotent repeated disposal, and continued cleanup after one effect fails. Register every subscription, background task, client, and dynamic factory with the scope that created it. Synchronous reload can schedule asynchronous cleanup; it is not a synchronous drain of unpreemptible work.

## Operational playbooks

### First installation

1. Inspect the manifest, requirements, source identity, compatibility report, and runtime dependencies.
2. Validate syntax, structure, Protocol conformance, and bounded sandbox behavior before activation.
3. Review the exact management mutation through the daemon's approval path; a missing gate fails closed.
4. Inspect fiber state, published tools, and `DRAFT` trust. Run a bounded read-only or synthetic workflow first.
5. Verify outputs and external effects separately from tool-call success.

Use `plugin_list` for the live `capability_report`, and `plugin_status` for tools, dependencies, fiber/generation, trust, usage, and advisor recommendations. Documentation or installed source alone does not prove runtime availability.

### Reload or rollback

Inspect `plugin_versions`, the intended artifact, dependencies, and active task references. Reload replaces the operational generation and invalidates future catalog snapshots; an in-flight turn retains its selected handler snapshot. Snapshot integrity does not prove continued resource availability or successful completion. Drain affected physical consumers before client disposal.

Trust is not reset by a normal reload. Only eligible `PRODUCTION` reload has its narrow exemption; other management changes remain governed. After rollback or reload, inspect state and run a bounded compatibility check. Do not overwrite an active source file and infer that the running daemon changed.

### Error-rate spike or security incident

Inspect recent structured failures, duration, trust transitions, and audit evidence. A health alert or quarantine recommendation is advice, not automatic disablement. Internal defects freeze trust; expected provider or input failures retain their own classification. Disable or remove through the governed management surface when intervention is needed, and verify the actual external effect before any repeat.

Re-enable restores admission of available source, not trust in a frozen plugin. An explicit reset returns a frozen plugin to `DRAFT` with cleared counters; successful calls alone cannot unfreeze it. Removal does not necessarily erase retained trust or audit rows. Use `plugin_remove(plugin_id, delete_source=True)` for live cleanup and source deletion; low-level file uninstall does not dispose the runtime.

### Duplicate identity

A duplicate plugin ID is refused rather than silently replacing the incumbent. Check the intended identity/version and use managed reload or rollback for replacement. A marketplace name or version string is not proof of successful live version replacement.

## Restart, persistence, and shared scope

| State | Survives restart? |
|---|---|
| Installed profile files and disabled configuration | Yes; rediscovery respects the profile's disabled set |
| Trust levels, streak counters, and frozen state | Yes, through profile persistence |
| Operational fiber objects | No; recreated by discovery and activation |
| Rolling usage sample deques | No; bounded in-memory samples restart empty |

Statistics include calls, successes/failures, average/P95 duration, and error rate over bounded recent samples. The default sample window is 500 per tool. Tool and sandbox timeouts are bounded; this is not a general per-plugin CPU/memory quota or universal rate limiter. Findings and optional telemetry have their own retention limitations; do not infer long-term per-call history from aggregate statistics.

Several TUIs in different workspaces can share one daemon/profile. Install, reload, disable, remove, and trust accrual are shared; plugins do not have a workspace-specific catalog. Conversation, context usage, artifacts, pending approvals, cancellation, and child ownership remain session-scoped. Any management change must account for all affected clients. Validate two concurrent workspaces during catalog changes, including independent identity, usage, results, and cancellation.

## Cache and disclosure integrity

Tool discovery is independent of operational admission and consent. Current-turn activation must resolve exact catalog names. A stable committed prompt prefix retains system text, tool schemas, and frozen append-only summaries byte-for-byte. Retrieved history, research notes, specialist output, and other volatile context belong outside that prefix. A catalog change invalidates future assemblies without reordering already-committed content.

## Task-reference and specialist lifecycle

Historical task handles require the active frozen task, one selected subtask, owned retained sources, and exact revision/digest validation. Scope disposal cancels owned reads and settles cache cleanup. A historical reference does not verify the current scene or authorize model disclosure.

Specialist handles pin immutable service, provider, codec, and task-contract revisions. Ordinary enabled edits affect later admission; disabling/removing an ID revokes all earlier generations and suppresses late results. Re-enable creates fresh admission and never revives revoked handles. Withdrawal/replacement of a provider, codec, or contract cannot silently switch the pending call's semantics.

Last-handle release closes its owned provider/client; shutdown closes remaining handles. Cancellation suppresses late results but does not preempt CUDA, force-kill thread-backed I/O, or stop external servers. Saved configuration and effective runtime publication are distinct outcomes. The configuration tool remains available even with an empty specialist catalog.

Evidence, consultation records, and plan lineage remain private and caller-owned. Explicit consultation references attribute advice, not permission; child sessions retain their own artifact and consultation authority. Physical inference has no implicit queue or transparent action-model failover. See [Models and Read-Only Specialists](../../guide/models/) for declaration, consent, revocation, and extension contracts, and [Cameras and Perception](../../hardware/vision/) for snapshot retention.

## Verification boundaries

Exercise invalid input, timeout, cancellation, disable/re-enable, reload, removal, restart, and duplicate identities. Test real approval routing in both runtime modes and concurrent clients when changing the command surface. Native serving, hardware deployment, embodiment qualification, and motion require separately authorized validation. Automatic cleanup, quotas, lifecycle integration, or health-driven disablement must not be claimed until the particular extension is wired and tested.
