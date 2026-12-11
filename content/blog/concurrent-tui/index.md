---
title: 'Two terminals, one daemon: preserving conversation identity'
summary: 'How shared runtime infrastructure supports concurrent workspaces while preserving each conversation, its context, and its task state.'
date: '2026-11-26'
authors: [LeapFlow Team]
categories: [Engineering]
tags: [sessions, daemon, tui, governance]
diagram: leapflow-system-lite
cover:
  alt: 'Runtime responsibilities from signals through context, decisions, actions, and experience'
---

A shared daemon can reduce duplicated services without combining the conversations that use them. For an agent runtime, this separation includes more than message history: task scope, workspace, context usage, pending actions, and approvals must remain associated with the originating session.

LeapFlow supports multiple terminal clients in different workspaces using one profile-owned `leapd`. This article explains the identity boundaries that make that arrangement useful and the checks an operator can use to evaluate it.

## Shared services, separate conversations

Consider two terminals inspecting different repositories. They may use the same model credentials and daemon process, while each conversation concerns a different workspace. A status request from either terminal must describe that terminal's session. The daemon's most recent activity is insufficient to identify the caller.

| Shared by a profile | Bound to a conversation |
|---|---|
| Model configuration and credentials | Session identity and history |
| Daemon and common services | Workspace and task scope |
| Available capability catalog | Context usage, active turn, and pending approvals |

Aggregate dashboards can summarize multiple sessions, provided they identify the view as aggregate. A client-specific display needs the corresponding session's state.

## Workspace binding

A conversation binds to the workspace of its first request. Explicit resume reopens that identity; it does not transfer the conversation to a different repository.

```bash
leap --resume SESSION_ID
```

Run this command from the original workspace. If the task belongs in another workspace, start a separate conversation there. This preserves the relationship between the task, its evidence, and the files it can affect.

## Status is part of the isolation boundary

Session-specific status, history, usage, and streamed output belong to the active conversation. If a request names no conversation, substituting another client's identity would provide misleading state.

A model or context change must also be reflected in ordinary session reporting. The displayed value should describe the executing conversation, including after reconnect or resume. A visually plausible status bar can still be incorrect if it reports another session's measurements.

## Evaluate concurrent use

1. Open two terminal clients in separate workspaces under one profile.
2. Run different read-only prompts so that their histories are distinguishable.
3. Inspect `/status`, `/usage`, and `/session` in each client.
4. Confirm that task state and context figures remain associated with the correct conversation.
5. Reconnect or resume from the original workspace and confirm the same boundary.

A shared daemon restart can interrupt both clients. Coordinate active work before service changes. If a fresh client unexpectedly receives another conversation's state, retain redacted diagnostics and report the isolation failure.

## A practical separation of concerns

Sharing infrastructure is compatible with isolated reasoning when identity accompanies every session-specific operation. Workspace binding gives that identity a concrete resource boundary, and accurate reporting makes the boundary inspectable.

See [Sessions and leapd](../../docs/guide/sessions/) for runtime modes, resume, and daemon management.
