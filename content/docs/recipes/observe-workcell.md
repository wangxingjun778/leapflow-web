---
title: Observe a Workcell Before Motion
weight: 3
---

**Goal:** inspect device declarations, connectivity, and observation freshness before considering motion. This workflow issues no actuator writes and does not perform commissioning.

## Prerequisites

Use an onboarded host and node, device declarations for the intended workcell, and authorization for any sensitive camera observations. Replace example identifiers and channel names with values from your device description.

## Validate declarations offline

```bash
leap hw validate path/to/device.yaml
leap hw validate --workcells
```

`validate` checks schemas without connecting to devices. Resolve unknown fields, missing roles, and declaration mismatches before live inspection.

```bash
leap hw list --json
leap hw describe arm_1
```

The listing should contain the expected device with its declared channels, units, and operating limits. A missing device requires investigation of admission and connectivity; it is not proof that the hardware is absent.

## Check reachability and health

```bash
leap hw probe arm_1                      # read-only connectivity check
leap hw status --json                    # transport health and recent events
leap hw read arm_1 joint.j1.position     # one channel
```

`probe` and `read` do not require a write mode or a permit. If `read` returns stale data, check that daemon sampling is active (`pause`/`resume` control sampling, not the device).

## Look at the cell

```bash
leap board
```

In the TUI, `/board devices` lists discovered peripherals and `/board device DEVICE_ID` opens a device view. `/board rescan` requests rediscovery. Opening a camera preview is a separate sensitive observation and follows its consent and lease requirements.

## Confirm the gates before you ask for motion

| Gate | How to read it |
|---|---|
| Declaration verified | Inspect the recorded operator confirmation and declaration digest; verification and commissioning are separate |
| Write mode | Inspect the owning node's mode: `permit_required`, `observe_only`, or explicitly selected `trusted_v1` |
| Permit issuer | In permit-required mode, confirm that the node trusts the host's signing public key |
| Readiness | Inspect declared preconditions and current observations; checks may apply during planning and execution |
| Frames and calibration | Confirm that the frames needed by the selected skill are valid with sufficient measured accuracy |

## Ask for a plan, not a motion

Select an installed read-only skill and inspect its declared effect. For example, request `perceive.snapshot` or `perceive.locate` where the camera, detector, and calibration are ready. Read-only execution still respects leases, freshness, and sensitive-capture consent.

The expected output is current evidence with timestamps and, where applicable, valid frame coordinates. It should report missing evidence rather than infer a current scene from a historical image. A motion plan is a separate request and requires the applicable review and execution authority.

## Finish and interpret the result

Successful observation establishes connectivity and current evidence, not physical readiness for every task. It does not commission a write, certify a grasp, or authorize motion. Close temporary previews and restore any sampling settings changed for diagnosis.

Know the intervention path before a later actuating task: `leap hw estop DEVICE_ID` invokes a halt without an approval prompt; `leap hw stop` shuts down the local node service. Neither command is equivalent to verified power-off. See [deployment shutdown behavior](../../hardware/deployment/).
