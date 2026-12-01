---
title: Calibration
weight: 6
---

LeapCalib calibrates a workcell's arm and cameras from the TUI so real-hardware tasks can use the results. Five steps; each is one copyable command or one chat request.

## 1. Connect

Prerequisites: LeapFlow installed on host and node, the node's declarations ready, the host's LLM configured.

```bash
# Host: create the signing key once. The private key stays in the host's profile.
leap hw permit-key
# Prints a key id, the PEM public block, and the key file path.
# Copy exactly the block from -----BEGIN to -----END (inclusive) into host-permit.pub.pem.

# Node: the public key and a token are required for a reachable port.
export LEAPFLOW_LHP_PERMIT_ISSUER_KEYS="$HOME/host-permit.pub.pem"
LEAPFLOW_LHP_TOKEN='YOUR_SHARED_TOKEN' leap hw serve --node-id edge01 --host 0.0.0.0

# Host: register the node.
export EDGE_LHP_TOKEN='YOUR_SHARED_TOKEN'
export LEAPFLOW_FLEET_NODES='[{"node_id":"edge01","endpoint":"tcp://NODE_ADDRESS:8767","token_env":"EDGE_LHP_TOKEN"}]'
leap daemon restart && leap hw list
```

## 2. Prepare the workcell

On the node, under `~/.leapflow/profiles/default/hardware/`: one device YAML per device in `devices/`, and the workcell YAML in `workcells/`. See [Workcells](../workcells/) for the full schema.

```bash
leap hw validate --workcells
leap hw verify YOUR_ARM_DEVICE_ID --as YOUR_OPERATOR_NAME   # every device that will move
```

If the node is already running, request a workcell reload in the TUI; editing the YAML alone does not reload it.

## 3. Print and mount the board

On a machine with the `vision` extra, using the node's workcell YAML:

```bash
leap hw board --workcell /absolute/path/workcell.yaml --out calibration-board.svg
```

Print at **100% / actual size**, not fit-to-page. Measure the ruler and a square; mount on rigid, flat backing.

- Wrist camera: keep the board stationary in the workcell.
- Fixed camera: keep it stationary where both cameras see it. If the board can ride rigidly on the flange, `calib.handeye` also works.

## 4. Calibrate from the TUI

These are chat requests, not shell commands. Use the qualified workcell from `hw_skill_list` (for example `edge01/bench`) and its camera role (for example `camera.wrist`). Submit one step at a time; review each preview before approving.

| Step | What to ask | Result |
|---|---|---|
| Inspect | "List hardware and skills for YOUR_WORKCELL; describe readiness and missing calibration. Do not move." | Live status; no motion |
| Bring up | "Run calib.bringup for YOUR_WORKCELL; show the gripper-travel preview first." | Bring-up record; opens and closes the jaws |
| TCP | "Run calib.tcp with method=declared and offset=[X,Y,Z] mm from my measured flange-to-tool offset." | TCP transform; no motion |
| Workspace | "Run calib.workspace with my measured bounds; preview verification first." | Workspace record; visits eight corners |
| Camera | "Run calib.handeye for YOUR_WORKCELL with camera=CAMERA_ROLE; show the complete plan before approval." | Camera transform with held-out verification |
| Fixed camera | `calib.bridge` → `calib.promote` → `calib.attest` | Bridge → `insufficient_accuracy` → `valid` after attestation |

Replace placeholders with measurements; stop and measure if unknown. Keep the board in the same mount. After any failure, inspect arm state before another run: motion may already have occurred.

## 5. Use the result

Skills resolve persisted calibration automatically.

1. Check camera, TCP, and workspace readiness and measured accuracy versus required limits. Proceed only with valid frames.
2. `perceive.locate` with a query returns base-frame coordinates without moving.
3. `grasp.propose` shows candidates without moving.
4. If `motion.sequence` is available, plan a slow pick-and-lift with the selected grasp; approve, then inspect with `hw_skill_status` and `arm.state`.

Calibration does **not** certify gripper pads, grasp success, clearance, kinematics, or policies.

## What is stored

Versioned records live in the node profile's `db/instrument.duckdb`, keyed by workcell and procedure: `tcp`, `workspace`, `camera.<role>` (transform, intrinsics, target mount, training poses, fit residuals) and their `.verify` / `.attestation` checks. `hw_skill_list` reports each frame as `valid`, `insufficient_accuracy`, or `drifted`; only valid frames resolve transforms.

Freshness follows `depends_on`: a changed TCP or intrinsics marks dependents stale. After mount, intrinsics, or TCP changes, restore the affected calibration before precision use.

## If a step is refused

| Refusal | Cause and response |
|---|---|
| Board scale mismatch / missing depth | Measure or reprint the board; check its declaration and depth alignment |
| Unreachable poses / poor fit | Reposition within the safe area; improve visibility and rigidity; follow reported parameter advice |
| Bridge refused (owner restarted, wrist record changed) | Nothing was captured. Confirm the wrist camera mount, copy the printed values into `calibration_bridge`, govern a reload |
| Bridge `insufficient_evidence` / `rejected` | Few corners: that camera's ROI or view is poor. Move the arm so the wrist camera sees the whole board frontally. Limits are not relaxed |
| Attest `drifted` | Usually the wrist view. Re-attest with a frontal, unoccluded wrist view |
| Unverified device / missing permit | Complete step 2; for permits check the node log for "permit issuer key not found" |

Never weaken safety or accuracy limits to pass.

## Offline computation

`leap-calib` is compute-only: it never captures, moves, or activates.

```bash
leap-calib inspect bundle.json
leap-calib replay bundle.json --only-accepted
leap-calib estimate bundle.json --method metric_motion.v1 \
  --request request.json --output candidate.json
```

Internals use meters and radians; skills use millimeters and degrees. `shadow` and `budget` are also compute-only.

## Shadow-only experiments

With `hardware.calibration_worker_enabled true` on the node and the `calibration_acquisition`, `calibration_reference`, and `calibration_motion` blocks declared, `calib.collect`, `calib.collect_poses`, and `calib.assess_motion` produce shadow candidates. `calib.collect_poses` moves and stays at the final pose. Numerical success does not install a usable frame and never replaces steps 3–5.

{{< source "src/leapcalib/README.md" "src/leapflow/hardware/calibration/" "src/leapflow/hardware/skills/builtin/calibration.py" "docs/plugins/hardware_init_calibration.md" >}}
