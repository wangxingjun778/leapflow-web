---
title: LeapBoard
weight: 7
---

LeapBoard is the observability surface for session analysis, signal health, and hardware peripherals. It uses server-driven UI and template lenses, not a second agent conversation engine.

## Open the board

```bash
leap board
leap board --no-open
leap board status
```

From an active TUI:

```text
/board
/board signals
/board status
/board templates
```

The TUI supplies its own session context. A standalone or aggregate view cannot silently substitute another client's conversation. Empty analysis and zero usage should be investigated as missing data or a binding issue, not interpreted as proof that nothing happened.

## Analysis versus service lifecycle

| Surface | Purpose |
|---|---|
| `/board refresh` | Re-analyze the current session/watch |
| `/board pause` / `/board resume` | Control analysis for the session/watch |
| `/board stop` | Stop the selected session/watch analysis |
| `leap board status` | List web-server instances |
| `leap board stop` | Stop the active profile's board servers |
| `leap board stop --all` | Stop this user's board servers across profiles |

The CLI server-stop operation and TUI analysis-stop operation are not interchangeable. `--all` affects other profiles; use it deliberately.

## Peripheral inventory and previews

```text
/board devices
/board device DEVICE_ID
/board preview DEVICE_ID
/board rescan
```

Listing peripherals does not open a camera. Preview establishes sensitive capture consent before the browser receives frames; a browser cannot approve on behalf of the user. Preview leases are bounded and managed by the owning runtime.

Frames may be absent because a device is busy, a lease expired, sharing is disabled, or no supported binary channel exists. Report the actual reason rather than treating a blank preview as a model failure.

## Templates and exposure

Templates describe presentation and analysis lenses. Built-in YAML templates ship with the package; user templates are managed through `/board templates`.

Keep the board bound to loopback unless you deliberately configure a wider bind address and secure the access path. Generated board URLs and access tokens are sensitive; do not paste them into public documentation or issue screenshots.

{{< source "src/leapflow/cli/commands/dashboard.py" "src/leapflow/dashboard/launcher.py" "src/leapflow/dashboard/templates" "src/leapflow/cli/commands/registry.py" >}}
