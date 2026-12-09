---
title: LeapBoard
weight: 7
---

LeapBoard presents session analysis, signal health, and hardware peripherals. Open it from a TUI for session-scoped analysis or use the standalone command to inspect available views.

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

Confirm the selected session before interpreting analysis. An aggregate view may summarize multiple conversations; a session view should show only its selected conversation. Empty analysis or zero usage can indicate missing data or a connection issue, so compare the board with `/status` and `/usage` in that session.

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
