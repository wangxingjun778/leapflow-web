---
title: Lifecycle and Trust
weight: 2
---

A plugin's state is the composition of three independent axes. A `PRODUCTION`-trust plugin can be operationally disabled with its fiber `DISPOSED`; trust is preserved and restored on enable.

## Runtime: the PluginFiber

Every plugin instance owns a fiber (`domain/plugin_fiber.py`) — a state machine with an `EffectScope` for deterministic cleanup.

```
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
   │         │  ↑
   │         v  │ retry
   │       FAILED
   └── activate (fast path, no async init) ──→ ACTIVE
```

- Illegal transitions raise `IllegalStateTransition`; dispose is idempotent and exception-safe.
- Each fiber carries a monotonically increasing `generation`. Engine caches key on `(plugin id, generation)`, so a reload cannot be served from a stale cache.
- Resources you register on `fiber.scope` are released in reverse creation order when the fiber disposes. A subscriber or thread that is not registered on the scope leaks past dispose.
- Each engine turn captures the catalog and handlers at turn start. A mid-turn reload or disable cannot replace an in-flight handler.

## Trust: Progressive Trust

```
          ≥5 successes     ≥20 successes     ≥50 successes
DRAFT ──→ CANDIDATE ──→ VERIFIED ──→ PRODUCTION
  ▲           │ ≥3 failures   │ ≥3 failures  │ ≥3 failures
  │           v               v              v
  │        demote          demote         demote
  └── internal_defect at any level → FREEZE until explicit reset
```

The diagram shows constructor defaults: 5 / 20 / 50 consecutive successes and 3 consecutive failures. `PluginTrustLedger` accepts thresholds at construction. Trust is per plugin, with durable state in `plugin_trust_state` under the profile. A frozen plugin cannot regain trust through success alone; explicit `unfreeze()` resets it to `DRAFT` with cleared counters.

Trust can support specific policy exemptions: a reload of a `PRODUCTION` plugin is auto-approved; anything below asks. Plugin trust, skill maturity, hardware-channel trust, and fiber lifecycle are independent. None substitutes for a physical skill's consent or a device channel's write policy.

## Operational state

| State | Mechanism | Enforced |
|---|---|---|
| enabled | Fiber `ACTIVE`, tools published | yes |
| disabled | `plugin_disable` → fiber disposed, tools removed | yes |
| disabled at boot | `Settings.disabled_plugins` skips registration | yes |
| removed | `plugin_remove` → disposed, optional source file deleted | yes |
| quarantined | Disabled + frozen trust + investigation flag | policy, human-driven |

## Governance

Every plugin-management mutation is `RiskLevel.HIGH` with `allow_permanent=False`, so no permanent grant can cover it. When no `plugin_approval_gate` is installed (non-daemon mode) all mutation tools fail closed. Read-only tools (`plugin_list`, `plugin_status`, `plugin_versions`, `plugin_propose`, `assess_compatibility`) never gate.

| Action | Approval |
|---|---|
| `plugin_install`, `plugin_rollback`, `plugin_disable`, `plugin_enable`, `plugin_remove` | Always human |
| `plugin_reload` | Auto-approved only at `PRODUCTION` |
| `/plugin generate` (user-invoked) | User invocation is consent; installs at DRAFT |
| `plugin_generate` (agent tool) | Content approval; `plugin_generation_enabled` |

## Admission is demand-driven

With `agent.admission_policy: demand_driven` (default), registration does not make a tool callable. Discovery exposes `self_describe`, `tool_search`, `tool_describe`, and `capability_expand`; `tool_describe` activates the exact schema within the current turn. A session keeps disclosed the tools it has already called, and an unloaded tool returns a recoverable `capability_unavailable` result rather than a provider failure. Activation never bypasses approval or trust.

{{< source "src/leapflow/domain/plugin_fiber.py" "src/leapflow/plugins/scoped_registry.py" "src/leapflow/security/risk.py" "src/leapflow/learning/plugin_trust.py" "src/leapflow/hardware/trust.py" "docs/plugins/plugin_lifecycle_management.md" >}}
