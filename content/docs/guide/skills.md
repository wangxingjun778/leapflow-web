---
title: Teaching and Reusing Skills
weight: 6
---

A demonstration is evidence of a workflow, not automatic permission to replay it. LeapFlow records scoped interactions, distills candidates, and evaluates reuse through normal governance.

## Start with a bounded demonstration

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

Curation manages archive/reactivate/pin state and update suggestions. The loop's observed successes and failures inform reuse, knowledge distillation, and trust; manual edits should not manufacture success evidence.

To finalize new evidence for an exact conversation session:

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

This runs the learning boundary and reports its durable work. It does not bypass `evolution.enabled`, validation, or plugin-mutation approval.

Node-local hardware skills are a separate execution surface described in [Workcells](../../hardware/workcells/).

{{< source "src/leapflow/cli/commands/teach.py" "src/leapflow/cli/commands/skills.py" "src/leapflow/cli/commands/run.py" "src/leapflow/cli/commands/evolve.py" >}}
