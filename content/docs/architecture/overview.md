---
title: System Overview
weight: 1
---

LeapFlow connects observations, task context, and governed actions. Its learning workflows retain evidence from demonstrations and execution so that later procedures and capability changes can be reviewed and evaluated.

This section explains the responsibilities that span terminal tasks, collaboration, and physical workflows. Start with the [Quick Start](../../getting-started/) when you need a runnable first task.

{{< diagram name="system" alt="Sources enter typed admission, feed context and the session OODA engine, act through governed surfaces, and return outcome evidence." caption="Runtime responsibilities. The boundaries support several workflows; they do not prescribe a single sequence for every task." >}}

## From an observation to an action

| Responsibility | Input | Result |
|---|---|---|
| Capture | Messages, file changes, images, measurements, and demonstrations | Observations that preserve source and time |
| Admit | An observation and its scope | Classified, privacy-checked evidence |
| Assemble context | The task and relevant admitted evidence | Bounded context for a model call |
| Decide | Context, available capabilities, and task constraints | An answer, a plan, an action request, or a request for intervention |
| Execute | A validated action and applicable approval | A bounded effect and its outcome |
| Retain feedback | Demonstration or execution evidence | Reviewable skills, knowledge, and change proposals |

Images and measurements retain their domain-specific content. Shared metadata supports routing and attribution without converting every observation into the same representation. Private recording evidence can be retained without broadcasting it or starting a reasoning turn.

## Decisions and feedback have different scopes

The execution loop uses Observe, Orient, Decide, and Act to address the current task. Learning and adaptation operate over wider evidence windows:

- **Demonstration learning** extracts a supported procedure from scoped media or live practice.
- **Execution feedback** evaluates retained attempts and proposes knowledge or document revisions.
- **Capability evolution** resolves a validated need against the live catalog, then governs any unmet requirement.

These workflows have independent triggers. Importing a demonstration does not start physical execution or change an installed plugin. See [Learning and Evolution](../evolution/) for their inputs, outputs, and review boundaries.

## Process boundaries

| Process | Responsibility |
|---|---|
| TUI client | User input, conversation display, and session identity |
| `leapd` | Profile-owned runtime with isolated conversation sessions |
| Hardware node | Connected devices, local skills, leases, and bounded observations |
| Plugin sandbox | Isolation for third-party code under the applicable policy |
| Device controller | Local control loops and time-critical safety behavior |

Multiple clients may share a daemon while retaining separate workspaces and conversations. Physical control stays on the device-owning node; safety intervention does not wait for a model response.

## Governance and evidence

Actions are bounded by declared effects, scope, risk, and applicable consent. Recovery checks known side effects before replay. Trust records reliability within a specific lifecycle; it does not grant general action authority.

The architecture supports research into improvement through repeated practice. Demonstrating improvement requires a defined task, controlled comparisons, independent outcome checks, and repeated trials. Artifact creation, declared suitability, and observed effectiveness remain separate conclusions.

## Explore a boundary

- [Signals](../signals/) for observation admission and routing.
- [Context and Memory](../context/) for information selection and retention.
- [OODA and Execution Depth](../ooda/) for task progression.
- [Approval and Recovery](../safety/) for consent, failures, and replay.
- [Hardware Protocols](../../hardware/protocols/) for device and node responsibilities.
