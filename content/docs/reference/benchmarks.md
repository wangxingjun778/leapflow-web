---
title: Benchmarks and LeapSpace
weight: 4
---

`src/benchmarks` is a standalone qualification suite and `src/leapspace` is an optional sandboxed app environment. Both ship in the distribution but keep their own boundaries.

## `leap-bench`

The suite measures LeapFlow against declared scenarios, records evidence, and evaluates readiness gates. It does not tune the runtime.

| Subcommand | Purpose |
|---|---|
| `list` | Benchmarks and adapters |
| `doctor` | Environment readiness |
| `run` | Execute a benchmark (per-benchmark subcommands) |
| `resume` | Continue an interrupted run |
| `report` | Summarize a result JSON |
| `gate` | Evaluate readiness gates |

| Module | Role |
|---|---|
| `manifest.py`, `manifests/` | Declared scenarios and their expectations |
| `registry.py`, `adapters/` | Adapter discovery; external adapters appear behind a Protocol |
| `runner.py`, `runtime.py` | Execution and the runtime under test |
| `metrics.py`, `evidence.py` | Measurements and durable evidence |
| `gates.py` | Readiness gates; a failed gate is a result, not a crash |
| `profiles.py`, `doctor.py` | Experiment profiles and environment checks |
| `native/` | Native (non-text) scenarios |
| `models.py`, `protocol.py` | Value types and the adapter contract |

Install with the `benchmark` extra (`gymnasium`, `numpy`, `pyarrow`). Experiment control planes — environment sources, fault injection, harness adapters — are plugins that drive production seams; they never register tools or impersonate approval, and synthetic signals are enabled only in an experiment profile.

## LeapSpace (`leapspace` extra)

`leapspace.app_space` is a CUA-sandbox app environment and evaluation harness: `harness.py`, `actor.py`, `apps/`, `tasks/`, `host_rpc.py`, `signal.py`, `event_view.py`, `action_lint.py`. Its PyQt6 / cua-sandbox stack is opt-in:

```bash
pip install 'leapflow[leapspace]'   # or: make space-sync
```

`cua-sandbox` supports Python 3.11–3.13 only, so that dependency is marker-gated. LeapSpace emits signals into the same perception pipeline (`perception/leapspace_source.py`); it is not a side channel.

## Qualification is separate from execution

A benchmark pass, a skill's successful run, or a policy producing action chunks each means only what that layer measures. Deployment, native, and embodiment qualification are separate evidence, reviewed by a person.

{{< source "src/benchmarks/" "src/leapspace/" "tests/benchmarks/" "pyproject.toml" >}}
