---
title: Robot Policies and Episodes
weight: 7
---

Learned policies run on the node behind the same gate chain as every other skill. Inference never moves anything; only a skill's gated motion writes to actuators.

## Robot stack

`leapflow.robot` is a LeRobot-derived facade behind the `robot_arm` transport: serial-bus arms, teleoperation, camera capture, episode export, and a policy registry (`vla_local`, `position_control`). Core code never imports the facade directly.

## Policies as devices

A policy or perception server appears as an HCP device through the `model_service` transport. Declarations retain HTTP; explicit `backend: provider` uses an owner-injected standard provider and requires managed deployment qualification.

In a workcell, `policies` describes how each served policy embodies:

```yaml
policies:
  cube:
    actions:
      arm: [joint.j1.position, joint.j2.position]
      gripper: [gripper.position]
policy: {tick_hz: 50}
```

`policy.run` streams action chunks at the configured tick rate. The servo loop that tracks those chunks stays on the firmware side.

## Episode recording

With an episodes directory configured, every actuating skill run is recorded under `<profile>/hardware/episodes/`: state, commands, and camera frames. `hw_skill_label` records the outcome label on a recorded episode.

Episodes are a curated dataset, not session cache. They do not expire with a session and are not scoped as sensitive session artifacts; review what they contain before training from or sharing them.

## Native requirements

Native VLA or world-action-model use requires the real processor and output decoder on the serving side plus separately approved deployment, native, and embodiment evidence. A client codec cannot add an unsupported native head. No serving-engine launch, download, deployment, or live qualification is automated.

## What a policy result means

- A successful `policy.run` means action chunks were produced and consumed under the skill's guards. It does not certify task success.
- Grasp and placement outcomes come from the grasp and perception skills' own verification, not from the policy's confidence.
- Teacher assessments from `model_query` are retrospective advice, not training signal applied automatically.

{{< source "src/leapflow/robot/" "src/leapflow/hardware/skills/builtin/policy.py" "src/leapflow/hardware/skills/builtin/episode.py" "src/leapflow/hardware/transports/" >}}
