---
title: Read-Only Repository Investigation
weight: 1
---

**Goal:** understand an unfamiliar codebase and produce a written summary without modifying files or running external actions.

## Prerequisites

Use a repository you are authorized to inspect and a configured primary model. Confirm that the repository content may be sent to that endpoint. The workflow uses model inference but requests no additional outbound actions.

## Start the investigation

State the requested output and read-only boundary explicitly:

```bash
cd ~/work/some-repo
leap --mock-host
```

```text
Summarize this repository's responsibilities, entry points, and dependencies. Read files only. Do not edit, create, or delete files, run state-changing commands, or invoke additional external services. Separate confirmed behavior from questions that need further investigation.
```

`--mock-host` replaces desktop operations. It does not mock the model, disable coding tools, or sandbox shell commands. The request constrains the intended workflow; inspect any proposed action and decline changes outside that scope.

## What to expect

- A summary organized by responsibilities, entry points, dependencies, and unresolved questions.
- `/status` reports this session's model, context usage, and platform; `/usage` reports token usage and cache metrics.
- Local files should remain unchanged. Approval behavior depends on action metadata and active policy, so do not rely on an expected prompt as the only check.

## Follow up in the same session

```bash
leap --resume SESSION_ID
```

```text
Which module owns request authentication? Compare it with how errors are classified.
```

Resume from the original workspace. Compare the follow-up answer with the initial summary and resolve inconsistencies. Check the workspace diff and newly created files; an empty checkpoint list alone does not prove that no tool changed state.

## Close out

- `/session pin SESSION_ID` keeps the investigation at the top of the list.
- `/session archive SESSION_ID` removes a finished conversation from the default listing.
- Do not paste API keys or private paths into the transcript you share.
