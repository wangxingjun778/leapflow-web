---
title: Device Readiness Reference
weight: 10
description: Declaration preconditions, classified refusals, calibration evidence, and execution boundaries.
---

This reference separates four facts that are often conflated: an operator reviewed the declaration, the device is currently ready, a coordinate frame meets measured accuracy requirements, and an action is authorized. Begin with [Readiness](../readiness/) for illustrative channel declarations and [Calibration](../calibration/) for the supervised procedure.

{{< diagram name="leapflow-write-gate" wide="true" alt="Declared channel conditions, action consent, and node execution controls form separate stages before a physical write." caption="Write governance. Feasibility is checked before consent; a granted action remains subject to node-local execution conditions." >}}

## Write-path contract

| Stage | Required evidence or declaration | Failure consequence |
|---|---|---|
| Resolve | Device and channel exist | Named resolution failure |
| Classify | Writable direction and matching effect | Refuse incompatible operation |
| Describe | Prior description when configured | Request the missing description |
| Bound | Value and rate within the envelope | Refuse the infeasible request |
| Readiness | Reachability and required readable interlocks | Classified repair before approval |
| Consent | Action descriptor and applicable grant | Refuse or request the policy-supported decision |
| Execute | Selected write mode, permits and local conditions | Preserve actual side-effect state |

`requires_interlocks` names comparisons in the device's `interlocks`. Operators are `eq`, `ne`, `lt`, `le`, `gt`, and `ge`; defaults are `eq` and `true`. Missing comparisons, unreadable channels, and failed reads are unsatisfied. A missing declaration is distinguished from a measured false state by `declared: false`.

The driver owns initialization and homing. A model's statement that a routine succeeded is not a readiness reading. HCP does not implement a vendor-specific device state machine or procedure runner.

## Refusal contract

A readiness failure returns `failure_code: not_ready`, `failure_class: device_not_ready`, `blocks_approval: true`, and `side_effect_state: none`. The human explanation and `repair.unmet` identify the same source channel, operator, required value, and declaration status.

`retryable: true` means that the identical command may become feasible after restoring the prerequisite. It does not authorize immediate retries or weakening the comparison. No approval is requested for an operation that cannot meet its declared conditions.

## Declaration confirmation

```bash
leap hw verify DEVICE_ID --as OPERATOR_NAME
```

Confirmation is recorded outside the YAML with operator identity, canonical declaration digest, and time. A legacy verifier string, missing digest, or changed declaration does not confirm the current revision. Under the default unverified-device policy, writable channels are downgraded to read-only; attempted writes then return `channel_not_writable`, not `not_ready`.

Confirmation establishes neither calibration nor current readiness. Halt support, valid envelopes, interlocks, and action approval remain independent. Use `leap hw init` for a current declaration template; the legacy `hc.v0` examples in the practical guide explain semantics, not a runnable vendor configuration.

## Preview and irreversible output

`dry_run: true` checks feasibility and reports the intended operation without action approval or actuator writes. Reads and probes may occur. A failed preview can report `interlocks_unsatisfied`; a successful preview grants no execution authority and reserves no future state.

Dispense remains irreversible output even when the channel declares reversibility. Each dispense command requires its own confirmation; session/profile reuse cannot substitute for that decision.

## Precision and settling

Positive `tolerance` normalizes deviation by absolute channel precision rather than envelope width. For the illustrative 0.5 °C tolerance, a 0.3 °C deviation is 0.6. This is a normalized observation, not a probability.

For `settling_model: first_order`, the effective wait is `max(settling_time_s, 5 × settling_tau_s)`. Observations before that wait are not scored as settled outcomes. The default is `step` with zero time constant. Real limits and time constants come from the device declaration and measurement.

## Calibration storage and validity

Versioned records preserve transforms, intrinsics, mounting, parameters, residuals, verification, and dependencies in the profile's instrument storage. Persistence owns record history; drivers and calibration methods own algorithms and units. Do not open runtime-managed databases as an operational shortcut.

| Frame state | Interpretation |
|---|---|
| `valid` | Eligible for transform resolution under its measured conditions |
| `insufficient_accuracy` | A result exists but its accuracy is not sufficient or established |
| `drifted` | Changed conditions invalidate the previous qualification |

A superseded TCP, intrinsics, or mount dependency makes affected records and plans stale. A small fit residual alone does not establish absolute accuracy.

## Supervised calibration procedure

1. Declare camera roles, frame parents, measured target dimensions, and a conservative measured `bootstrap_box`.
2. Export with `leap hw board --workcell /path/to/workcell.yaml --out calibration-board.svg`. Export requires vision dependencies and does not open hardware or overwrite an existing file.
3. Print at 100% actual size. Measure the ruler and squares; use rigid, flat mounting.
4. Inspect readiness, then review `calib.bringup`, `calib.tcp`, `calib.workspace`, and `calib.handeye` individually. Physical runs retain their normal previews and approval scopes.
5. Preserve target mounting during fit and held-out verification. `calib.verify` checks an existing valid version.

A stationary-board fixed-camera workflow uses `calib.bridge` to fit a candidate, `calib.promote` to install it initially as `insufficient_accuracy`, and `calib.attest` against a verified wrist reference to establish eligibility. A moving, board-free `calib.screws` estimate is another candidate path, not an accuracy certificate; it also needs attestation.

Held-out bounds must include the declared systematic uncertainty without double counting. Poor wrist visibility, long lever arms, changed identity, or stale calibration can dominate fixed-camera results. Improve the relevant evidence rather than increasing the allowed error.

| Refusal | Repair |
|---|---|
| Board scale mismatch or unchecked depth | Measure/reprint and check depth alignment/intrinsics |
| Too few reachable poses | Reposition inside the declared region; planning remains bounded |
| Changed owner or calibration dependency | Confirm mounting and apply the reported declaration change through governance |
| Insufficient accuracy | Re-measure or attest against a qualified reference |
| Stale dependency | Restore the changed component, then its dependents |

`calibration.max_target_scale_error`, `min_ring_scale`, and `ring_attempts` bound calibration behavior. They do not authorize blind physical retries or relaxation of qualification. Report measured accuracy and the task's required limit separately. See [Availability and Limits](../../reference/implementation-status/) before selecting experimental methods.
