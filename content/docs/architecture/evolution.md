---
title: Learning and Evolution
weight: 6
---

Learning turns outcomes into reusable knowledge. Evolution changes the plugin composition. Both are governed; neither runs by default.

## Learning boundary

When a session ends or `leap evolve --session ID` is invoked, the learning boundary processes new evidence:

1. **Analysis** (`analysis/`) segments and denoises trajectories.
2. **Signal fusion** (`signal_fusion/`) merges multi-scale observations.
3. **Distillation** (`skills/curator.py`, `learning/`) produces `DistillationCandidate` entries for skill updates.
4. **World model** (`world_model/`) issues `AdaptationVerdict` entries about what worked.
5. **Trust** accrues per plugin from observed outcomes.

Even with `evolution.enabled = false`, the world model still produces verdicts and distils knowledge.

## Evolution pipeline

```bash
leap config set evolution.enabled true
```

Observation → adaptation verdict → capability gap → resolution-first check → proposal → LLM code generation → multi-stage validation → dual approval → install at DRAFT trust → progressive accrual.

### Resolution before acquisition

A classified environment signal carries redacted provenance and becomes a capability requirement only when relevant to the active task. That requirement is resolved against the live catalog first. A satisfiable requirement is a recorded no-op; an unmet task-critical requirement follows the typed capability-unavailable path. No environment change creates a duplicate capability because it was observed.

### Environment is not authority

Environment sources, fault injection, and harness adapters are discoverable plugins that drive production seams. They must not register tools directly, hand-write observation records, impersonate approval, or introduce a parallel mutation path. Synthetic signals are enabled only in an experiment profile.

### Durable causality

Each observed delta preserves a redacted causal chain: source and before/after descriptors, evidence and requirement identifiers, resolution result, policy and approval decisions, affected plugin/version, validation and trust outcomes, and any rollback. A rejected gate or no-op is a first-class result.

## Trust lifecycle

| Level | Meaning |
|---|---|
| `DRAFT` | Installed but unproven; sandboxed |
| `CANDIDATE` | Some observed success |
| `VERIFIED` | Consecutive successes |
| `PRODUCTION` | Sustained success; eligible for approval exemptions |

Promotion requires consecutive successes; demotion follows consecutive failures; an internal defect freezes permanently. Trust is per plugin, persisted, and the only legitimate source of an approval exemption.

## Plugin self-management

The agent manages its own plugins at runtime: `plugin_list`, `plugin_status`, `plugin_plan`, `plugin_reload`, `plugin_enable`, `plugin_disable`, `plugin_generate`. All mutations require high-risk approval. Untrusted plugins run in a subprocess sandbox. Marketplace plugins are Ed25519-signature verified when trusted keys are configured.

Design document: [world_model_plugin_harness_evolution.md](https://github.com/modelscope/leapflow/blob/main/docs/world_model_plugin_harness_evolution.md).

{{< source "src/leapflow/evolution/" "src/leapflow/world_model/" "src/leapflow/learning/" "src/leapflow/skills/curator.py" "docs/world_model_plugin_harness_evolution.md" >}}
