---
title: Workcells and Node Skills
weight: 4
---

A workcell binds devices, coordinate frames, operating bounds, and models for a shared task. It supplies the context a skill needs beyond a single device declaration: the arm, gripper, camera, tool center point, camera-to-base transform, and permitted workspace.

## Workcell declaration

Workcells are human-authored YAML under `<profile>/hardware/workcells/`. The example below illustrates field groups, not a ready-to-run declaration. Replace identifiers, action lists, and physical measurements before validating it against your devices.

```yaml
workcell: piper_cell
roles:                                # role name -> device id (open: any [a-z0-9_.] name)
  arm: robot_piper_arm
  gripper: robot_piper_arm
  camera: realsense_d435if
  camera.wrist: wrist_cam             # a qualified role of the camera kind
frames:
  tcp:    {parent: flange, procedure: tcp.offset}
  camera: {parent: base,   procedure: handeye.eye_to_hand}
workspace:
  procedure: workspace.safe_box
  tool_cone_deg: 30
  bootstrap_box: {x: [150, 400], y: [-200, 200], z: [120, 400]}
home: {joint.j1.position: 0.0}
gripper_spec: {max_width_mm: 70, min_hold_width_mm: 3}
limits: {speed_pct_max: 30, default_speed_pct: 20, move_timeout_s: 20, max_steps: 64}
freshness: {drift_planar_mm: 8}
calibration: {max_tool_length_mm: 400}
models: {locator: grounding_sam}
grasp: {planner: top_down}
perception: {min_points: 40}
policy: {tick_hz: 50}
vision: {sync_tolerance_ms: 50, sync_attempts: 3}
policies:
  cube: {actions: {arm: [joint.j1.position, ...], gripper: [gripper.position]}}
calibration_target:
  {type: charuco, squares_x: 5, squares_y: 4, square_mm: 30, marker_mm: 22}
```

Never copy another robot's physical limits. Set actual device ids, roles, `tcp`, camera frame procedures (`flange` when wrist-mounted, `base` when fixed), a measured `bootstrap_box`, and the board's real `calibration_target` dimensions.

## Roles and admission

Roles are open. A role's *kind* is its first dotted segment (`camera.wrist` is a camera); the kind decides which admission rules apply; a skill asks for the exact role it uses. Every bound device is leased with the workcell, and every bound device with a writable channel is halted with it. An unknown field is refused.

The arm's pose and joint channels and the gripper's position channel must declare a positive `tolerance` (the gripper also a positive `settling_time_s`), since those are what "arrived", "stable", and "blocked" are judged by.

## Geometry comes from records

Frames and workspace geometry resolve from versioned calibration records. Plans identify the calibration versions they used; changing a referenced version invalidates the affected plans. Records may declare dependencies through `parameters.depends_on`, so superseding a dependency marks the dependent record stale.

`bootstrap_box` is the one exception to "never inline": a conservative box a skill declaring `region: bootstrap_until_measured` may plan in while no workspace record exists, and the only box `calib.workspace` verifies against.

## Models are devices

`models` names the model-service devices a skill may query (`model:<name>` in requirements). Swapping a detector or policy is a declaration change, not a skill change. `policy.run` streams action chunks from a served policy; `adapt.spec` describes how each policy embodies in the workcell.

## Node skills

Inspect `hw_skill_list` for the skill families available in the selected workcell. Availability depends on declared roles, dependencies, and readiness.

| Skill family | Purpose |
|---|---|
| `calib.*` | Bring-up, TCP, workspace, hand-eye, bridge, promote, attest, verify |
| `perceive.locate`, `perceive.snapshot` | Object geometry in base frame; passive frame capture |
| `grasp.propose`, `grasp.verify`, `grasp.cycle` | Grasp candidates, verification, pick cycles |
| `motion.sequence` | Model-written motion programs with guards |
| `policy.run` | Learned policy streaming |
| `scene`, `survey`, `clip`, `episode` | Scene registration, view planning, evidence clips, episode recording |

## Skill runtime

A skill is planned on the node and reviewed by its plan digest. Execution follows the configured write mode; permit-required actuation needs a run-scoped permit. The host-facing tools are `hw_skill_list`, `hw_skill_run`, `hw_skill_status`, and `hw_skill_stop`. `hw_skill_label` records an episode outcome label.

With an episodes directory configured, every actuating run is recorded as a training episode under `<profile>/hardware/episodes/`. Those episodes are a dataset the operator curates, not a session by-product.

Plans expire intentionally. A plan computed against a calibration version that has since been superseded is refused at execution rather than re-planned silently.

## Governed reload

Editing a workcell YAML does not reload a running node. Request a workcell reload through the TUI or the governed reload path so admission re-runs against the live registry.
