---
title: Teaching and Reusing Skills
weight: 6
---

LeapFlow learns from scoped live demonstrations and existing videos, retains reusable task knowledge, and evaluates later execution through normal governance. Learning and execution have separate permissions.

## Import an existing demonstration

Use media you are authorized to process, a primary model with suitable multimodal inputs, and `ffmpeg`/`ffprobe` on the runtime's `PATH`. Choose a goal and target skill before importing; selecting a workcell adds advisory alignment, not motion permission.

```bash
leap teach --from-video ./demonstration.mp4 \
  --goal "Document the demonstrated assembly procedure" \
  --skill assembly-procedure
```

Or in the TUI:

```text
/teach import ./demonstration.mp4 --goal "Document the demonstrated assembly procedure" --skill assembly-procedure
```

`--from-video` is repeatable for multiple sources. `--skill` selects an existing skill or names a new draft; `--workcell NODE/WORKCELL` explicitly selects a declared workcell for advisory alignment. Media import cannot be combined with live-recording `--resume`, `--timeout`, or `--field` options.

Import validates the scoped source, obtains structured understanding from the primary multimodal model, and assesses its contribution. When requested, it adds advisory alignment with declared workcell capabilities. The result may be a draft, clarification, reviewed contribution, or no-op. Import starts no recorder or actuator action.

Image-input models receive bounded frames from the video. Private evidence access and disclosure to a model remain subject to consent and service eligibility; a local file path does not establish where inference occurs.

### Read the result before reuse

- **Retained evidence:** inspect why understanding or publication remains incomplete. A missing observation stays an unknown.
- **Clarification or partial draft:** resolve the stated question, or explicitly accept a partial draft when offered. Completed analysis can survive an advisory failure.
- **New skill:** inspect the jointly validated `SKILL.md` and `task.json`, including goal provenance, subtasks, conditions, evidence, and unresolved requirements. New media-derived skills start at `DRAFT`.
- **Existing-skill contribution:** review the version-bound proposal before applying it. Importing never silently rewrites the selected document.
- **Reinforcement / no-op:** the footage adds no new procedure to that skill. A recorded no-op is a valid result, not a reason to create a duplicate.

Alignment distinguishes historical footage, device declarations, and fresh scene evidence. A supported capability correspondence is advice; it does not establish calibrated geometry, a verified current outcome, or permission to execute.

## Record a live demonstration

```bash
leap teach "Create a weekly summary in the current document"
```

Or from the TUI:

```text
/teach start Create a weekly summary in the current document
/annotate The next action chooses the summary destination.
/teach pause
/teach resume
/teach stop
/teach status
```

`/teach skip N` marks recent steps as noise; `/teach discard` discards the active recording. Queue commands such as `/pause` do not control recording.

Desktop teaching requires a working observation/control backend and the relevant OS permissions. Teleoperation and kinesthetic modes introduce their own hardware requirements and cannot be inferred from a GUI teaching example.

## What is retained

The recording path preserves events inside the declared scope and annotates potential noise. Analysis and distillation can then recover the goal, relevant steps, conditions, and reusable parameters without assuming every click was intentional.

A skill candidate has maturity and evidence. A plugin has operational lifecycle and trust. These are related but distinct concepts; do not use a skill's existence as proof that its plugin is trusted or its next execution is approved.

## Inspect the library

```bash
leap skills list
leap skills show SKILL_NAME
leap skills audit SKILL_NAME
leap skills export SKILL_NAME -o skill.json
```

Inspect exported artifacts for sensitive content before sharing. Importing a skill is not a grant to execute it.

```bash
leap skills import skill.json
leap run --skill SKILL_NAME --step
```

Step-through execution is useful for a first supervised run. Do not use `--auto` as a substitute for understanding side effects; it is not a universal waiver of deeper runtime gates.

## Curation and learning

```text
/skill
/skill show SKILL_NAME
/skill curator
```

Curation manages archive/reactivate/pin state and update suggestions. Recorded execution events feed retrospective teacher evaluation, retained knowledge, and pending document revisions. Manual edits do not establish successful execution.

Skill maturity, plugin trust, and hardware-channel trust are distinct. A draft's existence or confidence is not an execution grant. Physical reuse still depends on current workcell conditions, operation-specific calibration, applicable consent, permits, and side-effect verification.

To finalize new evidence for an exact conversation session:

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

This evaluates retained execution evidence and reports the resulting work. It does not automatically train model parameters or authorize a plugin mutation. Structural changes remain subject to `evolution.enabled`, validation, and applicable approval.

Node-local hardware skills are a separate execution surface described in [Workcells](../../hardware/workcells/). See [Learning and Evolution](../../architecture/evolution/) for all three feedback chains and the [technical blog](../../../blog/learn-evolve/) for their methodology.
