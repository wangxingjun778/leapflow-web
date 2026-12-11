---
title: 'Host plus node: separating reasoning from local hardware control'
summary: 'How task planning, node-local skills, and device control retain distinct timing and authority boundaries.'
date: '2026-11-12'
authors: [LeapFlow Team]
categories: [Physical AI]
tags: [hardware, lhp, hcp, deployment, robotics]
diagram: leapflow-hardware-stack
cover:
  alt: 'Device declarations, HCP interfaces, and the multi-node LHP fabric'
---

Physical control and model-driven planning operate at different timescales. A device needs bounded commands, current state, and local intervention even when a host sleeps, a model stalls, or the network disconnects. LeapFlow's host-plus-node deployment separates these responsibilities.

## Three modes

| Mode | Description |
|---|---|
| Host only | Edge node runs no LeapFlow runtime |
| Host + node | Host agent plus edge `leap hw serve` — recommended |
| Node only | Edge node operates independently |

Choose a mode according to device ownership and the required autonomy. Host-plus-node is the recommended arrangement for remotely connected equipment: planning, context, and approval stay on the host; device access and node-local skills stay near the hardware.

{{< diagram name="hardware" wide="true" alt="The host connects through LHP to nodes that own device access through HCP" caption="Responsibilities of device declarations, the node fabric, and device access. The diagram does not certify cross-device timing or successful execution." >}}

## Why split them

The separation addresses three requirements:

- **Independent timing.** Model calls can stall, retry, or be canceled while local control remains bounded.
- **Local intervention.** The node's stop path does not wait for a host reasoning turn.
- **Explicit communication.** Authentication, freshness, leases, and network failure become deployment checks.

## The node side

Use compatible LeapFlow versions on both sides. For a new installation, prepare the node profile and log directories, configure the host's permit-issuer public key, and create a protected connection token. Reuse existing keys and tokens when continuing an established deployment.

```bash
# Node: use the host's public PEM block; its private key stays on the host.
export LEAPFLOW_LHP_PERMIT_ISSUER_KEYS="$HOME/host-permit.pub.pem"
# Generate this token only for a new installation.
openssl rand -hex 24 > ~/.leapflow/.lhp-token && chmod 600 ~/.leapflow/.lhp-token
LEAPFLOW_LHP_TOKEN="$(cat ~/.leapflow/.lhp-token)" \
  leap hw serve --node-id edge01 --host 0.0.0.0 --port 8767 \
    --log-file ~/.leapflow/logs/lhp-node.log
```

`leap hw serve` runs the node in the foreground. A token is required when other machines can reach the port; the example stores it under the data root with owner-only permissions. `leap hw stop` shuts down the local node without certifying power-off or retained physical state. Follow the [deployment guide](../../docs/hardware/deployment/) for complete setup and shutdown behavior.

## From a task goal to a device operation

Network routing, device semantics, and vendor access form three responsibilities. Separating them keeps high-level planning independent of a particular device connection while preserving the node's local checks.

### LHP — LeapFlow Hardware Protocol Fabric

LHP carries device discovery, bounded requests, and status between the host and owning nodes. Connection authentication, execution permits, and node-local leases have distinct purposes. The host resolves capabilities against the current catalog rather than treating a declaration as proof of live availability.

### HCP — Hardware Context Protocol

The per-device contract, in two halves: a declarative half (channels, units, envelopes, interlocks, provenance) and an executable half of six methods — `open`, `close`, `read`, `write`, `probe`, `halt`. The shared interface supports discovery and governed operations across device types. Transfer of a skill to another device still depends on compatible capabilities, calibration, and current conditions.

### Southbound adapters

Platform drivers behind the same protocol surface: ROS 2, Piper, Feetech, RealSense, a local model service, and MCP endpoints for anything that already speaks it. A device adapter preserves the common discovery and execution boundaries.

## Approval bound to a plan

In `permit_required` mode, an approved plan receives a signed, single-use permit with scope and expiry limits. The node validates that permit and the plan digest before execution. Local safety checks remain active, and emergency halt is independent of planner approval. Other write modes have explicitly different behavior and require separate review.

A successful skill run reports the skill's result. Fresh observations and task-specific checks are still needed to establish that the intended physical outcome occurred.

## Where to read more

Continue with [HCP and LHP](../../docs/hardware/protocols/) for protocol responsibilities, [deployment](../../docs/hardware/deployment/) for connection setup, and [workcells](../../docs/hardware/workcells/) for skill planning and readiness.
