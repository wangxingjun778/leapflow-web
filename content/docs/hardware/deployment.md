---
title: Host and Node Deployment
weight: 3
---

Three deployment modes cover the common layouts. The recommended one keeps the host agent and the edge node as separate processes on separate machines or at least separate runtimes.

| Mode | Description |
|---|---|
| Host only | Edge node runs no LeapFlow runtime |
| Host + node | Host agent plus edge `leap hw serve` — recommended |
| Node only | Edge node operates independently |

## Host + node setup

Use the same LeapFlow revision on both sides.

```bash
# Node: a token is required whenever another machine can reach the port.
openssl rand -hex 24 > ~/.leapflow/.lhp-token && chmod 600 ~/.leapflow/.lhp-token
LEAPFLOW_LHP_TOKEN="$(cat ~/.leapflow/.lhp-token)" \
  leap hw serve --node-id edge01 --host 0.0.0.0 --port 8767 \
    --log-file ~/.leapflow/logs/lhp-node.log
```

On loopback (same machine or a tunnel), the token may be omitted: `leap hw serve --node-id edge01`.

The permit issuer public key must be present on the node:

```bash
export LEAPFLOW_LHP_PERMIT_ISSUER_KEYS="$HOME/host-permit.pub.pem"
```

A startup warning `permit issuer key not found` means every arm write will be refused later. Fix the path and restart.

```bash
# Host: register the node, then list its devices.
export EDGE_LHP_TOKEN='paste-the-token-here'
export LEAPFLOW_FLEET_NODES='[{"node_id":"edge01","endpoint":"tcp://NODE_ADDRESS:8767","token_env":"EDGE_LHP_TOKEN"}]'
leap daemon restart && leap hw list
```

The token is read from an env var (`token_env`), never pasted into settings. Omit `token_env` when the node uses none.

## Trust settings

| Setting | Question it answers | When |
|---|---|---|
| Shared token (`LEAPFLOW_LHP_TOKEN`) | Who may connect at all | Whenever other machines can reach the port |
| Permit issuer key | Is this command a plan the host approved? | Always, under the default `permit_required` write mode |
| Device verification (`leap hw verify --as`) | Has a person confirmed this declaration matches the real hardware? | Before any write; reads work without it |

`--write-mode trusted_v1` (token-only writes) and `observe_only` are labelled downgrades for isolated benches. A token only admits connections; motion always needs an approved plan.

## Fleet supervision

```bash
leap hw fleet reconnect [NODE_ID]
```

`reconnect` retries registering unregistered fleet nodes without a leapd restart. Unreachable nodes auto-retry on the configured heartbeat schedule.

## Stop the node

Run on the node, with the same user and profile:

```bash
leap hw stop                        # stop the sole local node and its workers
leap hw stop --node-id edge01       # select a node if several are running
leap hw stop --timeout 60 --json
```

`stop` uses the owning systemd user unit when present, preventing its restart policy from relaunching the node; otherwise it sends SIGTERM to the identified `serve` process. Repeated stops return `not_running`; ambiguous targets are refused. A timeout returns failure without sending SIGKILL.

### Stopping is not power-off or parking

- Graceful shutdown cancels runs and leases, attempts declared actuator halts, and releases camera streams, previews, and device connections.
- A Piper halt attempts a powered hold-in-place. Closing CAN sends no disable, reset, parking move, or gripper-open command. An enabled arm may remain energized and a gripper may retain its last command. Posture, holding torque, and object retention after disconnect are **not verified**.
- Node-side monitoring, deadman, and host remote control through this node are unavailable after exit.

The command prints these consequences and distinguishes cleanup completion from physical verification (`hardware_state_verified: false`). Resume with `systemctl --user start <owning-unit>` for a supervised node, or reuse the original `serve` command.

## Upgrade

A live daemon retains already-imported code. After an authorized upgrade on either side, restart the relevant runtime and inspect its reported version. A node restart has the physical consequences above.

{{< source "src/leapflow/cli/commands/hardware.py" "src/leapflow/hardware/lhp/node_lifecycle.py" "src/leapcalib/README.md" >}}
