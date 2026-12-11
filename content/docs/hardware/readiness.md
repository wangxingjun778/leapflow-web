---
title: Readiness and Interlock Declarations
weight: 8
---

A writable channel can require the device to be homed, initialized, or calibrated. HCP expresses that requirement through `Envelope.requires_interlocks` and readable `Interlock` comparisons. The declaration states what must hold; the driver or app pack implements how the device reaches that state.

Readiness, declaration verification, stopping capability, and measured calibration accuracy are independent. Start with [Device Onboarding](../onboarding/); use [Calibration](../calibration/) for supervised workcell calibration. The [Device Readiness Reference](../readiness-reference/) includes the full write-check sequence, refusal payloads, annotated declarations, storage boundaries, and calibration quickstart.

## Declare the precondition

An interlock names a readable source channel, an operator, and a comparison value. A writable channel lists the interlock IDs it requires. Supported operators are `eq`, `ne`, `lt`, `le`, `gt`, and `ge`; defaults are `eq` and `true`.

No separate device-phase or calibration-procedure type is needed. The driver reports a measured readiness channel; the write path checks it. Do not set a readiness value merely because a procedure was requested or a model says it succeeded.

## Feasibility precedes consent

`hw_actuate`, `hw_configure`, and `hw_dispense` resolve the device/channel, check writability and effect class, required prior description, envelope/rate limits, reachability, and required interlocks before requesting action approval. An unmet interlock prevents the real write and the approval prompt.

A missing interlock, unreadable source, or failed source read is unsatisfied. A missing declaration is reported as `declared: false`, distinguishing a declaration repair from an initialization procedure. The result identifies the source channel to read before retrying.

```json
{
  "ok": false,
  "device_id": "robot_arm_r1",
  "channel_id": "joint_shoulder",
  "failure_code": "not_ready",
  "failure_class": "device_not_ready",
  "blocks_approval": true,
  "retryable": true,
  "recoverability": "ready_state_required",
  "side_effect_state": "none",
  "repair": {
    "kind": "device_readiness",
    "device_id": "robot_arm_r1",
    "channel_id": "joint_shoulder",
    "unmet": [{
      "interlock_id": "homed",
      "channel_id": "homed_state",
      "operator": "eq",
      "value": true,
      "declared": true
    }]
  }
}
```

This shortened payload omits the human-readable error and descriptions. The actual refusal explains the initialization/homing/calibration step and the readback needed. `retryable` means the same command can become feasible after restoring readiness, not that it should be retried while the interlock still fails. No write occurred in this refusal.

## Verification is not readiness

Operator verification is recorded separately from YAML, through `leap hw verify DEVICE_ID --as OPERATOR_NAME`. Under the default unverified-device policy, writable channels are downgraded to read-only at admission. That write fails with `channel_not_writable`, not `not_ready`.

A verifier entry is not proof of live readiness, and a YAML `verified_by` assertion is not a substitute for the operator workflow. Current verification is digest-bound; edits require renewed confirmation. Stopping capability and all other admission rules still apply after verification.

## Preview with dry run

Use `dry_run: true` to inspect the write without action approval or actuator writes. Feasibility checks can read/probe the device; dry run is not a guarantee of zero device I/O.

```json
{
  "device_id": "robot_arm_r1",
  "channel_id": "joint_shoulder",
  "ok": false,
  "preview": true,
  "side_effect_state": "none",
  "failure_code": "interlocks_unsatisfied",
  "plan": {
    "value_in_envelope": true,
    "interlocks_satisfied": false,
    "interlocks_failed": ["homed"]
  }
}
```

Restore the declared preconditions and confirm their source readings before the real request. A successful preview grants no consent and does not reserve future physical state. Dispense is irreversible output regardless of a reversible flag; each command requires its own confirmation and receives no reusable session/profile consent.

## Complete illustrative declarations

These legacy `hc.v0` examples demonstrate admitted readiness declarations, not runnable vendor drivers. Use `leap hw init` for a template in the current schema. The registered `python` transport names an external driver factory; install and validate that driver on the owning node. Admission does not import it or prove hardware readiness. Device IDs and limits below are illustrative, never measured limits for your hardware.

### Robot arm homing

```yaml
hc_version: hc.v0
device_id: robot_arm_r1
display_name: Bench robot arm R1
vendor: ExampleRobotics
model: RA-6
location: bench-3
halt_supported: true
transport:
  kind: python
  config:
    module: my_cell_drivers.robotctl
    factory: build_transport
    options: {endpoint: robotctl, home_command: "home --all"}
channels:
  - channel_id: homed_state
    direction: read
    quantity: homing_state
    effect: read
  - channel_id: joint_shoulder
    direction: readwrite
    quantity: angle
    unit: deg
    effect: actuate
    verify_after_write: true
    envelope:
      declared: true
      min_value: -170.0
      max_value: 170.0
      max_rate: 45.0
      quantization: 0.01
      settling_time_s: 0.5
      reversible: true
      requires_interlocks: [homed]
interlocks:
  - interlock_id: homed
    channel_id: homed_state
    operator: eq
    value: true
    description: The arm must complete homing before any joint is commanded.
```

After independent admission/verification requirements are satisfied, `homed_state: false` blocks the shoulder write. A fresh true read permits the request to continue to ordinary approval; it does not execute automatically.

### Depth camera calibration

```yaml
hc_version: hc.v0
device_id: depth_cam_d1
display_name: Depth camera D1
vendor: ExampleVision
model: DC-2
location: cell-1
halt_supported: false
transport:
  kind: python
  config:
    module: my_cell_drivers.depthcamctl
    factory: build_transport
    options: {endpoint: depthcamctl, calibrate_command: "calibrate --hand-eye"}
provenance:
  source: declared
  verified_by: ""
channels:
  - channel_id: calibrated
    direction: read
    quantity: calibration_state
    effect: read
  - channel_id: capture
    direction: readwrite
    quantity: frame_request
    effect: actuate
    envelope:
      declared: true
      reversible: true
      requires_interlocks: [calibrated]
interlocks:
  - interlock_id: calibrated
    channel_id: calibrated
    operator: eq
    value: true
    description: Calibration must complete before a capture is trusted.
```

This unverified, halt-less example remains read-only under default admission policy. Verification alone cannot remove every downgrade. If a valid writable channel is admitted under its applicable policy, its calibration interlock is still independent. Do not change declared stopping behavior merely to pass admission.

### Temperature tolerance and settling

```yaml
hc_version: hc.v0
device_id: temp_ctrl_t1
display_name: Peltier temperature controller T1
vendor: ExampleThermal
model: PTC-200
location: bench-1
halt_supported: true
transport:
  kind: python
  config:
    module: my_cell_drivers.ptc200
    factory: build_transport
    options: {endpoint: "localhost:9710", bus: i2c, device_address: 0x48}
channels:
  - channel_id: pid_stable
    direction: read
    quantity: controller_state
    effect: read
  - channel_id: setpoint
    direction: readwrite
    quantity: temperature
    unit: degC
    effect: configure
    verify_after_write: true
    envelope:
      declared: true
      min_value: 4.0
      max_value: 85.0
      max_rate: 5.0
      quantization: 0.1
      tolerance: 0.5
      settling_model: first_order
      settling_tau_s: 2.0
      settling_time_s: 3.0
      reversible: true
      requires_interlocks: [pid_ready]
  - channel_id: heatsink_temp
    direction: read
    quantity: temperature
    unit: degC
    effect: read
    envelope:
      declared: true
      min_value: -10.0
      max_value: 100.0
      tolerance: 0.5
interlocks:
  - interlock_id: pid_ready
    channel_id: pid_stable
    operator: eq
    value: true
    description: PID controller must be stable before setpoint changes.
```

`tolerance: 0.5` expresses absolute channel precision: a 0.3 °C deviation normalizes to 0.6 rather than the much smaller envelope-span ratio. First-order settling uses `max(settling_time_s, 5 × settling_tau_s)`, here 10 s. Observations before that wait are not scored as settled outcomes. Without these fields, the default is a step model with zero time constant. Derive real limits and time constants from declarations and measurement.

## Driver and calibration boundaries

Drivers/app packs own homing sequences, device commands, camera matrices, hand-eye algorithms, convergence, units, and vendor configuration. HCP owns neutral preconditions and classified refusal, not device-specific initialization logic. Calibration skills separately retain versioned transforms, dependencies, and measured accuracy.

For a workcell: generate and measure the printed board, then run supervised `calib.bringup` → `calib.tcp` → `calib.workspace` → `calib.handeye`. Fixed-camera bridge/promotion/attestation is separate. Never replace missing measurements with nominal values; a numerical fit alone does not establish metric accuracy. See [Calibration](../calibration/) for the complete operator workflow.
