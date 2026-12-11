---
title: Feature Availability and Limits
weight: 5
---

Use this page to determine which capabilities fit your workflow and what must be configured before use. Availability depends on the installed release, profile settings, dependencies, model services, and connected devices.

## Inspect your installation

```bash
leap --help
leap doctor
leap config sources
leap hw list
```

Inside the TUI, `/tool` and `/plugin` show the live capability catalog. Check this catalog before relying on an optional feature. Python 3.10 or newer is required for the base runtime; the optional CUA sandbox requires Python 3.11–3.13.

## Availability labels

| Label | Meaning |
|---|---|
| Available | A supported user-facing workflow; local requirements still apply |
| Opt-in | Requires a configuration switch, dependency, or explicit permission |
| Preview | Suitable for supervised evaluation within stated limits |
| Requires external setup | A service or device must be deployed and qualified separately |

## Capabilities and prerequisites

| Capability | Availability | Requirements and limits |
|---|---|---|
| TUI and shared daemon | Available | Conversations remain isolated by session and workspace |
| Context and memory | Available | Context capacity and cache reporting depend on the selected provider |
| Live demonstration learning | Available | Observation backend and OS permissions; hub sharing needs the corresponding extra |
| Learning from videos | Available | Suitable primary multimodal model, admitted evidence, and `ffmpeg` / `ffprobe`; results require review |
| Retrospective feedback | Available | Retained session evidence and an eligible evaluation service; revisions remain proposals |
| Collaboration integrations | Available | Platform credentials, application setup, and permitted conversation scopes |
| App connectors and MCP | Available | Connector setup and applicable action approval |
| LeapBoard | Available | Enabled by default; visible device pages depend on declarations |
| Capability evolution | Opt-in | Disabled by default; proposals require live resolution, validation, and approval |
| Workflow copilot | Preview | Internal prediction design; display overlay remains pending. See [Workflow Copilot Design](../../architecture/workflow-copilot/) |
| Hardware discovery and node skills | Available | Declarations and reachable node for inspection; writes additionally need applicable verification, commissioning, and consent |
| Camera previews | Available | Capture permissions and compatible bindings; preview encoding uses the `vision` extra |
| Calibration | Available | Suitable observations; numerical solves use the `leapcalib` extra |
| Robot policies and episode recording | Preview | `robot` dependencies, external serving, and deployment and embodiment qualification |
| Model serving and offline policy training | Requires external setup | Configuration does not download models, start serving engines, or qualify physical execution |
| Plugin generation | Opt-in | Enabled generation service; generated plugins begin at `DRAFT` |
| Third-party plugin sandbox | Available | Applicable isolation policy and declared permissions |
| Benchmark evaluation | Opt-in | `benchmark` extra and a supported scenario |
| LeapSpace | Opt-in | `leapspace` extra and compatible sandbox environment |
| ROS 2 transport | Opt-in | A compatible ROS 2 environment with `rclpy` |

## Interpret results conservatively

A saved skill establishes a reviewable procedure. A teacher assessment supplies a judgment about retained evidence. A matching declaration establishes a candidate capability. Each needs additional evidence before it supports a claim of successful execution or improved performance.

- Sparse media may leave force, geometry, occluded intervals, and final states unresolved.
- Current physical conditions require fresh observations and operation-specific calibration.
- Plugin trust, skill maturity, and hardware-channel trust have independent scopes.
- Remote services require truthful processing-location declarations and appropriate disclosure consent.
- An installed dependency or a passed interface check does not establish workcell readiness.

## Continue with a workflow

- [Quick Start](../../getting-started/) for a first read-only task.
- [Teaching and Reusing Skills](../../guide/skills/) for demonstrations and review.
- [Hardware Onboarding](../../hardware/onboarding/) before physical execution.
- [Evaluation and Sandboxed Workflows](../benchmarks/) for interpreting qualification evidence.
