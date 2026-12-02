---
title: 'Two terminals, one daemon: why session identity belongs to the client'
summary: 'How a second TUI in another workspace ended up wearing the first one''s session id, and the rule that makes it impossible to repeat.'
date: '2026-11-26'
authors: [LeapFlow Team]
categories: [Engineering]
tags: [sessions, daemon, tui, governance]
cover:
  image: 'cover.jpg'
  alt: 'Abstract signal streams splitting into isolated channels'
---

Several TUIs in different workspaces sharing one `leapd` and one profile is a normal way to use LeapFlow, not an edge case. So when a change touches session routing, `status()`, stream metadata, or the client lease, it is not verified until two instances have been exercised side by side. One instance degrading another is a release blocker.

This post describes one such incident and the rule it left behind.

## The symptom

A user opened a second TUI in a second workspace. Every turn was rejected with a workspace mismatch, and the advice attached to the rejection — "start a fresh session" — could not possibly work. A fresh client re-adopted the same session id on its first status poll.

The cause was a daemon that answered the question "what session is this?" with "whichever session was most recently active," regardless of which client asked or which workspace it was in. A second TUI asked for status, received the first client's session, and adopted it as its own.

## Why the usual fixes fail

The tempting fix is to make the error message better. It is also the wrong layer: no message can rescue a client that has already been handed someone else's identity. The right fix is to make the handoff impossible.

That led to two rules that now govern the whole surface.

### Session identity belongs to the client that created it

A `session_id` is the client's own identity, not shared daemon state. Concretely: every RPC that returns session-scoped state — `status()`, stream chunk metadata, history, analysis — takes the caller's `session_id` and resolves *that* session. When the caller names none, the reply carries no session identity and no per-session figures, rather than a substitute.

On the client side the rule is symmetric. A client accepts a reported session id only when it matches its own, or when it has none yet (first assignment, or an explicit `--resume`).

### Cross-session fallbacks must be named for what they do

A resolver that answers "most recently active anywhere" is still valid for genuinely aggregate views, such as a dashboard summarizing all activity. But its name has to say so: `most_recent_any_client()`. A friendly name like "the current session" invites exactly the misuse that leaked one client's identity to another, and no code path that describes one caller may use it.

## Workspace binding is part of session identity

A session is bound to the workspace of its first request (`SessionRegistry.acquire`), and reuse from another workspace is refused with a `WorkspaceMismatchError`. Because correct clients cannot trigger this, a mismatch means one of two things:

- an explicit `--resume` into another workspace — the only legitimate cause, and what the message must name; or
- a defect — never something to tell the user to work around.

That reframing matters. The original error message treated a defect as a user problem and sent the user down a path that could not succeed.

## Push, don't infer

A daemon-mode TUI is a separate process. It seeds model, context length, and usage at startup, and can only learn about later changes from metadata the daemon returns. Any runtime value the status bar renders must travel on ordinary status and stream metadata — and on the mutation payload for command RPCs. A one-off change notification is not enough, because change detection can legitimately skip it.

The same principle applies in the other direction: when a value is *produced* by a specific engine, pass that engine explicitly rather than re-resolving it. Reading the template engine — `ctx.engine` — silently yields zeros, which is invisible in review and showed up as an empty LeapBoard and a status bar frozen at `0/<limit>`.

## What we check now

The concurrent-workspace tests run two clients in two workspaces against one daemon and assert that each sees only its own session, conversation, context usage, and turn state. The test is part of the regular suite, not a nightly job, because the failure mode is silent: everything looks fine until a second window opens.

{{< source "tests/test_concurrent_workspace_governance.py" "AGENTS.md" >}}
