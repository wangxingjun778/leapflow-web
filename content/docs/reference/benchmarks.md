---
title: Evaluation and Sandboxed Workflows
weight: 4
---

Use benchmark evaluation to measure behavior against a defined scenario. Use LeapSpace when a desktop task needs an isolated app environment. Both help collect evidence under controlled conditions; physical execution requires separate workcell qualification.

## Prepare an evaluation

Define the task, allowed inputs and actions, initial conditions, success criteria, and intervention policy. Record the installed runtime and model configuration. Keep sensitive content out of evaluation artifacts you intend to share.

The benchmark commands require the optional `benchmark` dependencies:

```bash
python -m pip install 'leapflow[benchmark]'
leap-bench --help
leap-bench list
leap-bench doctor
```

Inspect the selected scenario's help before running it. A scenario may require external data, a model service, or a device environment.

## Benchmark workflow

| Command | Purpose |
|---|---|
| `list` | Discover scenarios and adapters |
| `doctor` | Inspect environment readiness |
| `run` | Execute a selected scenario |
| `resume` | Continue an interrupted evaluation |
| `report` | Summarize a saved result |
| `gate` | Compare results with readiness criteria |

A failed readiness gate is an evaluation outcome. Retain it with the underlying measurements so that a missing dependency, an incomplete attempt, and a task failure remain distinguishable.

## Interpret the evidence

Report the evaluation domain and criteria alongside the result. Separate task completion, intervention rate, side effects, latency, and model cost when those measures are available. Repeat trials and include changed conditions before drawing conclusions about reliability or transfer.

Benchmark results describe the tested configuration. They do not automatically tune the runtime, authorize actions, or establish readiness for a different environment.

## LeapSpace

LeapSpace provides an optional sandboxed app environment for desktop-task evaluation:

```bash
python -m pip install 'leapflow[leapspace]'
```

Its CUA sandbox dependency requires Python 3.11–3.13. Review the environment's available applications and task permissions before use. Sandboxed observations enter the same admission and decision boundaries as other sources; sandboxing does not grant authority over unrelated host resources.

## Physical qualification

A policy response, a successful node skill, and a benchmark result answer different questions. Validate serving compatibility, deployment behavior, and the physical embodiment separately. Before motion, confirm device commissioning, calibration, current observations, and applicable consent.

See [Robot Policies](../../hardware/policies/) and [Validation and Change Management](../development/) for the next stage.
