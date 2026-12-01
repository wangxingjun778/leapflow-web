---
title: Read-Only Repository Investigation
weight: 1
---

**Goal:** understand an unfamiliar codebase and produce a written summary without modifying files or running external actions.

## Scope the request

State the boundary in the request itself. Approval prompts exist for mutations; a clearly read-only request keeps the turn inside that boundary and avoids paying attention on gates you do not need.

```bash
cd ~/work/some-repo
leap --mock-host
```

```text
Summarize the architecture of this repository. Read files only. Do not edit, create, or delete anything, do not run shell commands that change state, and do not call external services. Cite the files you relied on.
```

`--mock-host` keeps the desktop-control backend out of the loop so the run depends only on chat and file tools. Drop it once you want the agent to observe your desktop.

## What to expect

- Discovery tools (`self_describe`, `tool_search`, `tool_describe`) are exposed first under demand-driven admission; the agent activates the exact read tools it needs within the turn.
- `/status` shows the session's model, context usage, and platform; `/usage` shows token usage including cache hit rates. A second TUI in another workspace reports only its own figures.
- If the agent reaches for a mutating tool, you get an approval prompt describing exactly what would change. Decline it; the turn continues with the refusal recorded.

## Follow up in the same session

```bash
leap --resume SESSION_ID
```

```text
Which module owns request authentication? Compare it with how errors are classified.
```

The session keeps the tools it already used disclosed, so follow-up turns skip the discovery round trip. Checkpoints list recent file snapshots (`/checkpoint`) — for a read-only run that list should stay empty; if it does not, something wrote.

## Close out

- `/session pin` keeps a useful investigation at the top of the list.
- `/session archive` hides a finished one from the default listing.
- Do not paste API keys or private paths into the transcript you share.

{{< source "src/leapflow/cli/cli.py" "src/leapflow/cli/commands/registry.py" "src/leapflow/tools/" >}}
