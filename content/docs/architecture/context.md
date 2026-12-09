---
title: Context, Memory, and Cache
weight: 3
---

Context selection determines which observations, instructions, and capabilities a model can use for the current decision. LeapFlow progressively discloses relevant information within the configured context budget and retains useful knowledge across turns.

## How context is assembled

| Stage | Purpose |
|---|---|
| Select | Identify task-relevant tools, instructions, and evidence |
| Compress | Summarize retained material while preserving the information needed for the task |
| Store | Apply retention and capacity limits to memory layers |
| Retrieve | Bring relevant knowledge into the current decision |
| Assemble | Combine stable instructions with current task context |
| Cache | Reuse a stable prompt prefix where the provider supports it |

Progressive Context Disclosure limits unnecessary detail. The selected context may expand when a task requires additional evidence or capabilities. Summaries are bounded representations; consult underlying evidence when exact observations or action outcomes matter.

## Memory and retention

| Layer | Role |
|---|---|
| Episodic | Recent events, subject to retention and entry limits |
| Working | Task-relevant material within a token budget |
| Semantic | Retained general knowledge |
| Narrative | Consolidated accounts of activity |
| Evolution | Capability history and adaptation records |

A memory entry is evidence for what was retained at a particular time. Current scene conditions, credentials, and device readiness still require live checks.

## Configure capacity

```bash
leap config show memory.working_max_tokens
leap config list memory
leap config llm show
```

`memory.working_max_tokens = 0` derives capacity from the active context window; a positive value sets an explicit cap. Configure the model's context length to its supported limit. Retrieval is also bounded by the installed prefetch settings and timeout.

## Prompt caching

Stable instructions and retained summary segments form a reusable prefix. Changing task structure, tools, or model configuration can invalidate that prefix. Per-turn observations and retrieved knowledge remain separate from stable content where the provider format supports this distinction.

Caching improves reuse of compatible prompt content. It does not enlarge the provider's context window or establish that the selected information is sufficient for the task.

## Inspect usage and resume behavior

Use `/usage` and `/status` in the active session to inspect context consumption and available cache metrics. Cache reporting depends on the provider; missing metrics should be treated as unavailable measurements.

The default `session_resume_cache_policy: cache_priority` preserves compatible prompt and tool information for resume. A provider change or structural task change may still prevent cache reuse.

See [Models](../../guide/models/) for provider configuration and [Sessions](../../guide/sessions/) for workspace-bound resume.
