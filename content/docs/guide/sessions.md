---
title: Sessions and leapd
weight: 4
---

The daemon is shared infrastructure; a conversation session remains the identity of the client that created it.

## Runtime modes

```bash
leap
leap --no-daemon --mock-host
LEAPFLOW_DAEMON=0 leap --mock-host
LEAPFLOW_PROFILE=work leap
```

Chat and interactive mode normally connect to, or start, the active profile's `leapd`. If the daemon is unavailable, the CLI can fall back to in-process, volatile-capable operation. Inspect the status rather than assuming persistence and integrations are identical in both modes.

Each profile owns its configuration, credentials, databases, and daemon. Multiple TUIs in different workspaces can share one profile/daemon without sharing conversation identity.

## List and resume conversations

In the TUI:

```text
/session
/session pin SESSION_ID
/session archive SESSION_ID
```

To explicitly resume:

```bash
leap --resume SESSION_ID
```

Resume from the session's original workspace. Sessions bind to the workspace of their first request; cross-workspace reuse is refused. A new client must not inherit another client's session merely because that session was most recently active.

Conversation listings and teaching-session listings are different surfaces. `leap skills sessions` concerns the skills/teaching path, not a replacement for `/session`.

## Manage the daemon

```bash
leap daemon status
leap daemon start
leap daemon stop
leap daemon restart
```

Start/stop/restart change service state and may interrupt other clients of that profile. Coordinate active turns and pending approvals before a restart. `--force` is an explicit escalation for daemon shutdown, not a normal recovery step.

`/attach [REQUEST_ID]` is for reconnecting to an existing surviving turn after connection loss. It does not start a new task or grant new action authority.

## Check concurrent sessions

Open two terminals in different workspaces using the same profile. Start a short task in each, then inspect `/status` and `/usage` independently.

Each terminal should retain its own session, conversation, context usage, and task controls. A shared dashboard may summarize multiple sessions, but a session-specific view should show only the selected conversation. Restarting the shared daemon can affect both terminals; canceling a task in one session should not cancel the other.

See [the concurrent-session walkthrough](../../../blog/concurrent-tui/) for a complete validation sequence.

## Diagnose an unexpected mismatch

If you explicitly resumed from another workspace, return to the original workspace. If a fresh client unexpectedly reports a foreign session, retain daemon/client diagnostics and report an isolation defect; repeatedly creating clients is not a reliable workaround.
