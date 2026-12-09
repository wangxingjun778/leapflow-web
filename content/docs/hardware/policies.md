---
title: Robot Policies and Episodes
weight: 7
---

Learned policies run on the node behind the same gate chain as every other skill. Inference never moves anything; only a skill's gated motion writes to actuators.

## Robot operations

The `robot_arm` transport exposes configured arm operations. Teleoperation, camera capture, episode export, and local policy execution require their corresponding device and policy dependencies. Inspect the live device and skill listings before choosing a workflow.

## Policies as devices

A policy or perception server appears as an HCP device through the `model_service` transport. HTTP endpoints and explicit `backend: provider` configurations have different deployment requirements. Qualify the serving backend and its output interpretation before using it for actuation.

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

Raw episode datasets, summarized attempt records, and short-lived image evidence have distinct retention policies. Summarized attempts have a default 90-day retention; raw exports follow their configured storage lifecycle. Review sensitivity and permitted use before retaining, training from, or sharing these artifacts.

### Record a physical demonstration

`episode.record` captures teleoperation evidence without issuing actuator commands. Its motion surface is read-only, but it holds the workcell device lease throughout the recording and requires `CONSENT_EACH_RUN`. The observed follower motion is recorded as demonstration evidence, not as commands issued by the recorder.

Episode export supports Parquet and MP4, with JSON and individual-frame fallbacks when optional dependencies are absent. Offline training is a separate workflow. Retrospective evaluation uses retained session events and does not require raw dataset export.

See [Learning and Evolution](../../architecture/evolution/) for the demonstration, feedback, and capability-change boundaries.

## Native requirements

Native vision-language-action or world-action-model use requires a compatible input processor and output decoder on the serving side. Validate model deployment, supported action representation, and embodiment alignment separately. Formatting a client request cannot add a model capability that the serving backend does not support.

## What a policy result means

- A successful `policy.run` means action chunks were produced and consumed under the skill's guards. It does not certify task success.
- Grasp and placement outcomes come from the grasp and perception skills' own verification, not from the policy's confidence.
- Teacher assessments from `model_query` are retrospective advice, not training signal applied automatically.
