---
title: 'Host plus node: the deployment that keeps the arm out of the laptop'
summary: 'Why LeapFlow recommends a separate edge process for hardware, and what the three protocols between the plan and the motor actually do.'
date: '2026-11-12'
authors: [LeapFlow Team]
categories: [Physical AI]
tags: [hardware, lhp, hcp, deployment, robotics]
cover:
  image: 'cover.jpg'
  alt: 'Abstract robotic arm reaching through streams of signal light'
---

A robot arm does not care that your laptop went to sleep. It cares that the command it was following has stopped arriving, and that it has no idea whether the last one landed. Everything about LeapFlow's hardware deployment follows from taking that asymmetry seriously.

## Three modes

| Mode | Description |
|---|---|
| Host only | Edge node runs no LeapFlow runtime |
| Host + node | Host agent plus edge `leap hw serve` — recommended |
| Node only | Edge node operates independently |

Host-only is the right starting point for a workcell that is watched the whole time and has no runtime of its own. Node-only is for an edge box that must keep going when the host is gone. But the layout that covers the common case is host + node: the agent, the model, the context, and the approvals stay on the host; the device access stays next to the device.

## Why split them

Three reasons, in order of how much pain they prevent.

**The agent is heavy and unreliable; the device is light and must be reliable.** An OODA loop with a frontier model in it will stall, retry, and get cancelled. A motor driver should not inherit any of that. Splitting the two lets each fail in its own way without the failure cascading across the boundary.

**Halting must never wait for the planner.** When something goes wrong on the node, the stop path is local. It does not round-trip through the host's queue, and it does not ask the model anything. A halt that waits for a reasoning step is not a halt.

**The network is a real component.** Once the host and node are separate, the link between them becomes something you name, secure, and test. Better to design for it than discover it.

## The node side

Use the same LeapFlow revision on both sides. A token is required whenever another machine can reach the port.

```bash
openssl rand -hex 24 > ~/.leapflow/.lhp-token && chmod 600 ~/.leapflow/.lhp-token
LEAPFLOW_LHP_TOKEN="$(cat ~/.leapflow/.lhp-token)" \
  leap hw serve --node-id edge01 --host 0.0.0.0 --port 8767 \
    --log-file ~/.leapflow/logs/lhp-node.log
```

`leap hw serve` runs the node in the foreground; `leap hw stop` stops a running node. The token file lives under the profile with owner-only permissions, and the node refuses connections without it.

## Three protocols from plan to motor

The stack between "the plan says move to pose P" and "the motor turned" has three layers, and each one exists so the layer above does not have to know what is below it.

### LHP — LeapFlow Hardware Protocol Fabric

The control plane between the host agent and edge nodes. It owns node discovery, leases (who is allowed to drive which device right now), signed permits (what a node will accept, in advance), and attestation (that the node is the node it claims to be). LHP is also the transport over which the host learns what a node can do, so capabilities are *resolved* against a live catalog rather than assumed from a config file.

### HCP — Hardware Context Protocol

The per-device contract, in two halves: a declarative half (channels, units, envelopes, interlocks, provenance) and an executable half of six methods — `open`, `close`, `read`, `write`, `probe`, `halt`. A camera, a gripper, and a model service all speak the same six words. That is what lets a skill written against "a device" run against hardware that did not exist when the skill was written.

### Southbound adapters

Platform drivers behind the same protocol surface: ROS 2, Piper, Feetech, RealSense, a local model service, and MCP endpoints for anything that already speaks it. A new device is a new adapter, not a new path through the agent.

## Permits, not permission

The important word in the stack is *permit*. A node does not ask the host whether each command is allowed; it holds a permit, signed with Ed25519, that names the plan digest it was issued for. A command that does not match the digest is refused locally. This is what makes the halt path short and the approval path auditable at the same time: approval happened once, for the plan, and every subsequent command proves it belongs to that plan.

## Where to read more

The [hardware documentation](../../docs/hardware/protocols/) walks through the three protocols with the wire-level detail, and the [deployment guide](../../docs/hardware/deployment/) has the full host + node setup including the host-side configuration.

{{< source "README.md" "docs/plugins/hardware_init_calibration.md" "tests/test_lhp_permit.py" >}}
