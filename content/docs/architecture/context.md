---
title: Progressive Context Disclosure
weight: 3
---

Progressive Context Disclosure (PCD) selects the smallest sufficient context for each model invocation. Tools, history, memory, reasoning, streaming, and risk are planned together. Observable insufficiency can justify expansion; every turn does not start with the full catalog.

## Pipeline

| Stage | Responsibility |
|---|---|
| Filter | Select relevant admitted evidence rather than forwarding all raw observations |
| Compress | Preserve intent and marked, frozen summary segments |
| Store | Separate working, episodic, semantic, and narrative retention |
| Retrieve | Select goal-dependent evidence and tools; preserve the base prompt when retrieval fails |
| Assemble | Execute a `PromptAssemblyPlan` appropriate to the current decision |
| Cache | Keep stable prefixes byte-identical and volatile context outside them |

## Prefix stability

A stable prefix consists of the static system body, tool catalog text, and frozen append-only summaries. Retrieved memory, semantic focus, and changing session summaries belong in a separate volatile-context message. Moving such content into the stable head can increase cost and time to first token without producing a visible exception.

Static prompt anchors are structural contracts. Changes to known static headings and the terminal anchor require corresponding cache-split updates. Compression must not mutate, remove, or reorder frozen summaries.

Commitment is monotonic within a task: `UNCOMMITTED → COMMITTED`. Enforcement is revocable. A posture change, tool error, slash command, or transform retry can invalidate the frozen disclosure snapshot; stabilization rebuilds it without reversing commitment.

## Measuring behavior

`/usage` reports provider-supplied usage and cache metrics. Per-turn, token-weighted cumulative, and cold-start-excluded steady-state hit rates answer different questions. A provider that omits cached-token fields makes these measurements incomplete.

Resume policy can retain the system prompt and tool schema to favor a stable first resumed prefix. Other policies may prioritize fresh context. Neither policy guarantees a provider cache hit, since cache retention and eligibility are provider-dependent.

## Trade-off

Insufficient disclosure can reduce answer quality without an explicit error; excessive disclosure adds cost and weakens prefix reuse. Inspect assembly plans, task outcomes, and provider metrics together. A low token count alone does not establish a sufficient prompt.

See [Adaptive deliberation](../adaptive-depth/) and [Model configuration](../../guide/models/).
