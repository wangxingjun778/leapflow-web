---
title: "Plugin Lifecycle Specification"
weight: 6
description: "Independent runtime, trust, and operational states; governed mutations, restart behavior, and revocation."
---

A plugin lifecycle must explain both availability and the evidence supporting continued use. Runtime activation, reliability history, and operational configuration have independent meanings. This specification complements [Lifecycle and Trust](../lifecycle/) and the [development contract](../plugin-development/).

## Three state axes

| Axis | States | Meaning |
|---|---|---|
| Runtime fiber | `PENDING`, `DRAFT`, `LOADING`, `ACTIVE`, `FAILED`, `UNLOADING`, `DISPOSED` | Lifecycle of one operational instance |
| Trust | `DRAFT`, `CANDIDATE`, `VERIFIED`, `PRODUCTION`; frozen flag | Evidence accumulated per plugin |
| Operational configuration | Enabled, disabled, removed | Whether installed capability is admitted |

An active plugin can have draft trust. A production-trust plugin can be disabled. A `DRAFT` fiber is an isolated candidate, not merely a trust label.

### Runtime transitions

```text
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
              ↓
            FAILED → LOADING

PENDING → DRAFT → ACTIVE  (validated candidate promotion)
```

Dependency-free plugins may activate directly. Dependency-bearing plugins wait for available providers. Failed loading remains observable and is retried only through the owning lifecycle. Draft candidates publish no live handlers before atomic promotion.

A new instance receives a generation identity. Reload disposes the old fiber, replaces the instance, publishes the new catalog, and invalidates future assemblies. Current turns retain their handler snapshots, not continued ownership of disposed resources. Async calls can still fail when another client reloads their provider.

### Resource disposal

`EffectScope` owns registrations, subscriptions, tasks, clients, and child scopes. Disposal handles children first, releases effects in reverse registration order, is idempotent, and continues after an individual cleanup failure. Dynamic interceptor/codec/factory registration needs an explicit undo effect.

Synchronous reload may schedule async cleanup. It does not synchronously drain native or thread-backed work. Cancellation suppresses late results; it cannot force-stop an external server or prove that a pending external effect did not occur.

## Progressive trust

| Level | Default evidence |
|---|---|
| `DRAFT` | New or unproven plugin |
| `CANDIDATE` | 5 consecutive successes |
| `VERIFIED` | 20 consecutive successes |
| `PRODUCTION` | 50 consecutive successes |

Three consecutive failures cause demotion. An internal defect freezes trust until an explicit reset returns the plugin to `DRAFT` with cleared counters. Successful calls, re-enabling, or ordinary reload do not unfreeze it. Disabling does not erase trust history.

Trust follows the recorded plugin, not a workspace-specific catalog. It does not establish correctness for every input, successful physical outcomes, or blanket permission to act. Skill maturity, skill evolution, hardware-channel trust, and fiber lifecycle remain separate.

## Governance matrix

| Operation | Governing boundary | Result to inspect |
|---|---|---|
| List/status/versions | Read-only inspection | Live tools, generation, trust, dependencies, usage |
| Install | Applicable high-risk management approval and validation | Exact artifact, staged checks, publication, draft trust |
| Reload | Management approval; narrow exemption for eligible `PRODUCTION` plugins | New generation and future catalog |
| Rollback | Governed version replacement | Selected artifact and active version |
| Disable | Governed management mutation | Removed admission and owned resource cleanup |
| Enable | Governed management mutation | Source/dependencies available; trust unchanged |
| Remove | Governed live disposal; optional source deletion | Unregister, reload metadata cleanup, file result |
| Generate | Enabled generation service and applicable workflow policy | Generated, validated, staged, or installed outcome |
| Trust reset | Explicit supported administrative intervention | Draft probation and cleared freeze/counters |

Management mutations do not receive permanent grants. Missing required approval fails closed. The reload exemption does not authorize unrelated mutations. Inspect installed help for user-initiated generation behavior; generation and artifact installation are distinct decisions, and changed source cannot reuse an exact-artifact grant.

Use `plugin_remove(plugin_id, delete_source=True)` for live removal with source deletion. A marketplace file-uninstall primitive alone cannot dispose a running instance. The self-management capability protects itself from self-disablement.

## Discovery and disclosure

Built-ins, profile files, marketplace installation, and explicit registration publish tool plugins. `ToolPlugin` has no setuptools entry-point group. Other extension categories use their documented registries/groups and may have different lifecycle owners.

`agent.admission_policy: demand_driven` exposes compact discovery before exact schemas become callable. Activation resolves names in the owning turn's snapshot. Skill dependencies, validated current-turn plans, and exact tools already used by that session can supply disclosure; entire categories are not implicitly retained. Activation grants no approval or trust exemption.

Committed prompt prefixes preserve stable system text, tool schemas, and frozen summaries. Retrieved evidence and specialist results belong outside the prefix. Catalog mutations affect future assemblies without rewriting the current turn's committed content.

## Operational playbooks

### First installation

1. Review identity, source digest/signature, requirements, compatibility, and dependencies.
2. Validate structure, import, Protocol conformance, and bounded isolated behavior.
3. Approve the exact management mutation through its normal path.
4. Inspect the live capability report, fiber/generation, and draft trust.
5. Exercise a bounded read-only case, then separately verify any supervised effects.

An installation success establishes a candidate interface. It does not certify device readiness or task effectiveness.

### Reload or rollback

Inspect recorded versions and all active consumers. Coordinate affected clients and drain physical consumers before disposing their resources. Apply the managed operation; inspect the new generation, enabled state, and dependencies. Run a bounded compatibility case. Overwriting a file does not prove that the daemon changed.

If an in-flight operation fails, retain side-effect state before recovery. A stale handler reference is not permission to replay an uncertain mutation.

### Failure or security incident

Inspect classified failures, trust transitions, timing, and redacted audit evidence. Health findings and quarantine recommendations are advisory, not automatic disablement. Use governed disable/remove when intervention is justified. Verify any external effect before repetition.

Repair and explicit trust reset are separate operations. Re-enable does not restore trust in frozen code. Do not edit persistence rows as a routine public recovery procedure.

### Duplicate identity

Registration refuses collisions instead of replacing the incumbent. Check the intended version and use managed reload/rollback for replacement. A marketplace version string does not establish live version identity.

## Persistence and shared scope

| State | Restart behavior |
|---|---|
| Profile source files and disabled configuration | Retained and respected during rediscovery |
| Trust, streak counters, frozen state | Retained through profile persistence |
| Fiber objects and generation-bound resources | Recreated |
| Rolling per-tool usage samples | In-memory window restarts empty |

Usage summaries include counts, successes/failures, average/P95 duration, and recent error rate. The default sample window is 500 per tool. Bounded tool/sandbox timeouts are not universal CPU/memory quotas, rate limits, or durable per-call histories.

Multiple TUIs in separate workspaces share profile catalog changes and trust accrual. They retain separate conversation identity, history, context usage, artifacts, approvals, cancellation, and child ownership. Validate concurrent clients when changing shared catalogs; aggregate reporting must be labeled as aggregate.

## Specialist service lifecycle

Specialist declarations are profile-only. Saving durable configuration and publishing effective runtime state are separate outcomes. Configuration management remains available with an empty specialist catalog; no extra watcher or execution loop is implied.

Handles pin service, provider, codec, and task-contract revisions. Ordinary enabled edits affect subsequent admission. Disabling/removing an ID irrevocably revokes prior handles and suppresses late results; re-enable admits fresh handles, never old ones. Provider/codec/contract withdrawal also invalidates calls rather than silently substituting semantics.

Last-handle release closes the owned provider/client; shutdown closes remaining resources. Cancellation does not stop remote serving engines or force-preempt native compute. Physical model use has no implicit queue or transparent action-model failover.

See [Models and Read-Only Specialists](../../guide/models/) for bounded checks, processing locality, egress, and revocation.

## Historical references and physical execution

Task handles require an active frozen task, exact revision/digest, one selected subtask, and caller-owned retained sources. Disposal cancels reads and settles owned cache cleanup. Historical evidence does not prove current conditions or grant network disclosure.

Consultation records attribute advice, not authority. Child evidence remains child-owned. Physical execution independently checks workcell consent, calibration, freshness, device bounds, leases, write mode, and applicable permits. A controlled stop or completed native run is not a whole-task success label.

## Enforcement limits

| Mechanism | Supported boundary | Not implied |
|---|---|---|
| Per-turn snapshot | Stable selected handler identity | Continued resource availability or successful completion |
| EffectScope | Owned cleanup and late-result suppression | Forced preemption of all work |
| Sandbox | Applicable subprocess isolation and timeout | Universal resource/security certification |
| Health findings | Inspectable advice | Automatic remediation |
| Progressive trust | Recorded reliability and narrow policy exemptions | Arbitrary action or physical permission |
| Other subsystem Protocols | Discoverable extension contracts | Universal fiber-managed reload |

Active signal sources use their active-source/perception lifecycle; gateway and provider integrations must document their own reload ownership. Test timeout, cancellation, disable/re-enable, removal, restart, duplicate identity, approval, and two concurrent workspaces. Serving deployment, embodiment qualification, and real motion require separately authorized validation.
