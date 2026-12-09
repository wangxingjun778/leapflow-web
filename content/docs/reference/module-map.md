---
title: Capability and Extension Guide
weight: 2
---

Choose an extension by the responsibility it needs to add. Tools perform actions, signal sources provide observations, gateways connect conversations, and hardware interfaces describe and operate devices. Each uses the runtime's existing permission and lifecycle boundaries.

## Choose the right interface

| Need | Extension | Public contract | Guide |
|---|---|---|---|
| Add an agent-callable operation | Tool plugin | Declared inputs, outputs, effects, and execution policy | [Tool Plugins](../../extending/plugins/) |
| Add an observation stream | Signal source | Typed observations with source, time, and scope | [Signals and Gateways](../../extending/signals-and-gateways/) |
| Connect a messaging platform | Gateway adapter | Conversation identity, inbound classification, outbound actions | [Signals and Gateways](../../extending/signals-and-gateways/) |
| Connect a model service | Provider or specialist declaration | API format, input capabilities, processing location, and limits | [Models](../../guide/models/) |
| Describe a device | Hardware context provider | Channels, units, operating bounds, and interlocks | [Hardware Extensions](../../extending/hardware/) |
| Operate a device | Hardware transport | Open, close, read, write, probe, and halt | [Hardware Protocols](../../hardware/protocols/) |
| Run a node-local procedure | Node skill | Planning, lease ownership, consent, progress, and cancellation | [Workcells](../../hardware/workcells/) |
| Share a reusable procedure | Skill artifact | Goal, steps, conditions, evidence, and maturity | [Skills](../../guide/skills/) |

## Discovery and permissions

Inspect available capabilities in the installation where they will run:

```text
/tool
/plugin
```

```bash
leap hw list
leap config llm services show
```

Discovery shows a declared interface. Execution additionally depends on enabled state, installed dependencies, input validity, applicable consent, and current environmental conditions. A hardware transport belongs on the device-owning node; a model declaration requires a separately available service.

## A common extension workflow

1. Define the task the extension supports and the observations or effects it requires.
2. Declare a bounded interface, including side effects, resource ownership, and cancellation behavior.
3. Install it within the intended profile or device node.
4. Inspect discovery and run read-only checks.
5. Validate a supervised, bounded task before broader use.
6. Retain outcomes and review failures, dependency changes, or permission changes.

## Boundaries to preserve

- Incoming observations retain source identity and scope before influencing a decision.
- A suggested action remains data until the normal execution path approves it.
- Background resources must stop when an extension is disabled or unloaded.
- A plugin's reliability history does not authorize unrelated actions or physical writes.
- An extension may be unavailable without preventing unrelated capabilities from operating.

See [Lifecycle and Trust](../../extending/lifecycle/) for operational state and [Validation and Change Management](../development/) for a practical validation sequence.
