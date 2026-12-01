---
title: Context, Memory, and Cache
weight: 3
---

Each model call receives the smallest sufficient context. Progressive Context Disclosure (PCD) keeps one execution loop but never defaults every turn to full disclosure.

## Pipeline stages

| Stage | Module | Behavior |
|---|---|---|
| Disclose | `engine/context/context_disclosure.py` | Reads `x_leapflow` metadata from tool declarations; substring inference is a deprecated fallback with a warning |
| Compress | `engine/context/context_compressor.py` | `CompressionStage` pipeline; `SummarizeStage` marks output `_compressed_summary: True` |
| Store | Layered memory + DuckDB | Retention by layer, hot and cold separation |
| Retrieve | `engine/context/context_focus.py`, `memory/`, BM25 tool retrieval | Goal-relevant retrieval, not wholesale injection |
| Assemble | `engine/prompt_assembler.py` | Selects a `PromptAssemblyPlan` per call |
| Cache | `engine/prompt_cache.py`, `engine/prefix_commitment.py` | Byte-stable static prefix; volatile content in a separate system message |

## Prefix stability is correctness

The stable prefix — static system body, tool catalog text, frozen summary segments — must be byte-identical across consecutive turns within a committed task. Volatile per-turn content (memory retrieval, distilled knowledge, semantic focus, session summary) is injected as a separate `_volatile_context: True` system message so the cache optimizer excludes it.

`AnthropicCacheStrategy` splits the system prompt using anchors in `prompt_cache.py`. Editing the unified template's static headers requires updating that anchor set in the same change.

`SummarizeStage` and `DropStage` never mutate, reorder, or remove messages carrying `_compressed_summary: True`. Those segments belong to the prefix.

## Prefix commitment

`CommitmentStatus` moves only from `UNCOMMITTED` to `COMMITTED` within a task. The enforcement snapshot — frozen disclosure level, tool set, system prompt hash — breaks on structural disruptions (posture change, tool error, slash command, transform retry) and re-establishes when the prefix stabilizes.

## Memory layers

| Layer | Role |
|---|---|
| Episodic | Short-term events; TTL and entry caps apply |
| Working | Token-budgeted; `memory.working_max_tokens = 0` derives capacity from the active context window |
| Semantic | Promoted long-term knowledge |
| Narrative | Story-like consolidation |
| Evolution | Capability tracking |

Prefetch injects at most `memory_prefetch_limit` entries per turn, bounded by `memory_prefetch_timeout_s`.

## Cache observability

`TurnUsageTracker` reports per-turn, token-weighted cumulative, and steady-state cache hit rates. Provider adapters propagate `cached_tokens` (OpenAI-compatible) or `cache_read_input_tokens` and `cache_creation_input_tokens` (Anthropic). A provider that omits these keys leaves the metric blind.

## Session resume

`session_resume_cache_policy: "cache_priority"` persists the system prompt and tool schema at turn end and freezes them on resume, so the first resumed turn can hit the prefix cache. New system-prompt fields must be captured by `_last_system_prompt` or the resumed prefix diverges.

{{< source "src/leapflow/engine/context/" "src/leapflow/engine/prompt_assembler.py" "src/leapflow/engine/prompt_cache.py" "src/leapflow/engine/prefix_commitment.py" "src/leapflow/memory/" >}}
