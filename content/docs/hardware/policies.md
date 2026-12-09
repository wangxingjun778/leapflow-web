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

Raw episode datasets, summarized `PhysicalEpisode` records, and short-lived image evidence have different owners and retention policies. `LearningBridge` persists summarized attempts in DuckDB with a default 90-day retention; raw dataset exports follow their own storage lifecycle. Review sensitivity and permitted use before retaining, training from, or sharing any of these artifacts.

### Record a physical demonstration

`episode.record` captures teleoperation evidence without issuing actuator commands. Its motion surface is read-only, but it holds the workcell device lease throughout the recording and requires `CONSENT_EACH_RUN`. The observed follower motion is recorded as demonstration evidence, not as commands issued by the recorder.

`robot/episode_export.py` can export Parquet and MP4, falling back to JSON and individual frames when optional dependencies are missing. Offline training is separate. Retrospective teacher evaluation reads retained session events and does not require dataset export.

See [Learning and Evolution](../../architecture/evolution/) for the demonstration, feedback, and capability-change boundaries.

## Native requirements

Native VLA or world-action-model use requires the real processor and output decoder on the serving side plus separately approved deployment, native, and embodiment evidence. A client codec cannot add an unsupported native head. No serving-engine launch, download, deployment, or live qualification is automated.

## What a policy result means

- A successful `policy.run` means action chunks were produced and consumed under the skill's guards. It does not certify task success.
- Grasp and placement outcomes come from the grasp and perception skills' own verification, not from the policy's confidence.
- Teacher assessments from `model_query` are retrospective advice, not training signal applied automatically.

{{< source "src/leapflow/robot/" "src/leapflow/hardware/skills/builtin/policy.py" "src/leapflow/hardware/skills/builtin/episode.py" "src/leapflow/hardware/transports/" >}}
