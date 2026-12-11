---
title: Approval, Failure, and Recovery
weight: 5
---

Approval establishes authority for a scoped action. Recovery determines what can safely follow a failure. Trust records reliability. These mechanisms answer different questions and must not substitute for each other.

## A single recovery decision point

All model, tool, system, and security failures enter `RecoveryCoordinator` through a typed `FailureEnvelope` carrying source, category, recoverability, and side-effect state. Registered strategies return decisions and receive outcome feedback.

| Constraint | Reason |
|---|---|
| Classify local defects by type before provider errors | A programming error must not trigger compression, credential rotation, or provider failover |
| Bound deadlines and retry costs | Recovery must terminate within a turn budget |
| Carry actionable termination | A stopped turn explains the failure and available next step |
| Preserve diagnostics | Tool output, JSON, and traceback identifiers must survive rendering intact |

Provider-call exception handling covers the call itself. Post-response telemetry and learning have separate failure containment; they must not turn a valid provider response into a failed turn.

## Side effects constrain replay

| State | Meaning for automatic replay |
|---|---|
| `NONE` | Replay may be considered under the applicable strategy and budget |
| `UNKNOWN` | Verify effects or obtain user-mediated continuation; do not assume nothing happened |
| `PARTIAL` | Preserve earlier effects and checkpoint before continuation |
| `COMMITTED` | Do not repeat a potentially irreversible action automatically |

A failed side-effecting tool stops remaining calls in the batch according to declared execution policy. Recovery then blocks replay when effects are uncertain or present. Declared idempotent operations have different retry semantics because reapplication converges.

## Proportionate consent

Consent is bound to the action, session, workcell, version, or cap actually granted. An existing grant can cover work within that scope; it must not become a general exemption. Physical write checks remain at the device-owning node, independent of upstream approval.

A halt uses the device's declared controlled-stop behavior. Holding a load, disabling an output, self-locking, and taking no action are distinct results. Losing the network connection is not evidence of stopping.

See [Write governance](../../hardware/readiness/) and [Plugin trust and lifecycle](../../extending/lifecycle/).
