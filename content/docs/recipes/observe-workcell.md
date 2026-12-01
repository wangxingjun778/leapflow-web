---
title: Observe a Workcell Before Motion
weight: 3
---

**Goal:** confirm that every device in a workcell is declared, verified, readable, and fresh — without issuing a single write.

## Inspect declarations offline

```bash
leap hw validate path/to/device.yaml     # schema check, nothing is loaded
leap hw list --json                      # admitted devices
leap hw describe arm_1                   # full reference: channels, units, interlocks, provenance
```

`validate` refuses unknown fields rather than ignoring them. Fix declaration problems here, before any process touches the device.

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

Inside LeapBoard, `/board devices` lists the peripherals LeapFlow can see and `/board device <id>` opens one device's page with previews for each declared channel. `/board rescan` picks up a hot-plug. A device that is physically present but absent from the list has no matching declaration or provider; that is a declaration gap, not a board bug.

## Confirm the gates before you ask for motion

| Gate | How to read it |
|---|---|
| Declaration verified | `leap hw verify arm_1` succeeds; the digest recorded at commissioning matches |
| Write mode | Device or workcell `write_mode`; `permit_required` is the default |
| Permit issuer | Node startup log names the public key it trusts; `leap hw permit-key` generates a pair |
| Readiness preconditions | Declared on the device; an unmet precondition refuses the plan, not the run |
| Frames and calibration | `calib.*` skills report residuals; an uncalibrated frame keeps perception skills in refusal |

## Ask for a plan, not a motion

Perception and survey skills (`perceive.*`, `survey`) are `EFFECT_READ`: they may run under the normal lease and freshness checks without a motion permit. Ask for those first and look at the scene before any `grasp.*` or `motion.sequence` request. When you do request motion, the host returns a plan with a digest; approving the digest approves exactly that plan.

## Stop

`leap hw estop <device>` holds actuators under power and never requires approval. `leap hw stop` performs the declared halt. Know which one your device supports before the first write — `describe` lists it.

{{< source "src/leapflow/cli/commands/hardware.py" "src/leapflow/hardware/skills/protocol.py" "src/leapflow/hardware/skills/builtin/" "src/leapflow/dashboard/" >}}
