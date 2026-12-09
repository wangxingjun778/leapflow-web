---
title: Implementation Status
weight: 5
---

These pages describe the source snapshot pinned in `data/implementation.yaml` — version {{< impl-field "version" >}}, revision `{{< impl-field "revision" >}}`. The table records what the code contains, not what any installation has enabled. Inspect the live catalog (`/tool`, `/plugin`, `leap hw list`) before relying on a surface.

## Baseline

| Item | Value |
|---|---|
| Version | `{{< impl-field "version" >}}` |
| Revision | `{{< impl-field "revision" >}}` |
| Default LLM transport | OpenAI-compatible; Anthropic native transport behind the `anthropic` extra |
| Python | 3.10+ (per `pyproject.toml`); `cua-sandbox` only 3.11–3.13 |

## Status by area

| Area | Status | Notes |
|---|---|---|
| TUI, `leapd`, session isolation | Available | Concurrent TUIs in different workspaces are a supported scenario |
| OODA engine, recovery coordinator, side-effect gating | Available | Internal defects freeze trust; every halt carries an `InteractionRequest` |
| PCD, prefix cache, resume cache policy | Available | `session_resume_cache_policy: cache_priority` by default |
| Skills, live teach mode, hub sync | Available | Live recording requires the appropriate observation backend; hub needs the `hub` or `huggingface` extra |
| Finite media learning | Available, model- and evidence-bound | `learn_from_media`, `/teach import`, `leap teach --from-video`; primary multimodal model, admitted evidence, bounded analysis, advisory alignment, and DRAFT publication |
| Retrospective teacher and document revisions | Available, service-dependent | Sealed session events feed durable evaluation; knowledge persists and document changes remain review proposals |
| Gateway: Feishu, DingTalk, Telegram, webhook, API server | Available | Platform credentials and app setup required |
| App connectors, MCP client | Available | MCP approval defaults to `mutating_only` |
| LeapBoard | Available, on by default | `dashboard_enabled: true`; SDUI templates |
| Evolution and capability proposals | Opt-in | `evolution_enabled: false` by default; live resolution before acquisition, governed mutation, and separate effect verification |
| Copilot | Opt-in | Disabled in journeys to keep replay deterministic |
| HCP device declarations, `leap hw` | Available | Device declarations are human-authored; hardware enabled by default |
| LHP node, node skills, leases, permits | Available, qualification-bound | Motion requires a commissioned device, write mode, and permits |
| Cameras, frames, perception skills | Available | `vision` extra for the preview encoder |
| LeapCalib | Available | `leapcalib` extra (numpy) for solves; contracts are stdlib |
| Robot policies, episode recording | Preview | Requires `robot` extra, a serving side, and separate deployment and embodiment qualification |
| Native VLA / world-action models | Design intent, not automated | No serving launch, download, or live qualification is automated |
| Plugin generation (`/plugin generate`) | Opt-in | `plugin_generation_enabled: true` and an LLM provider; installs at DRAFT |
| Plugin sandbox | Available | `requires_sandbox` defaults to true for third-party plugins |
| Benchmarks | Available | `benchmark` extra; gates are evidence, not tuning |
| LeapSpace | Opt-in | `leapspace` extra; Python 3.11–3.13 for the sandbox |
| ROS 2 transport | Opt-in | Activates when `rclpy` is importable; not a pip dependency |

## Known limitations

- Plugin trust defaults to 5 / 20 / 50 consecutive successes; its ledger accepts thresholds at construction. Hardware-channel thresholds have separate device `TrustConfig` overrides. Do not assume one configuration controls every trust model.
- Sparse media can support an observed relation or ordering while leaving mechanics, force, calibrated geometry, and unseen intervals unresolved. A saved draft is not evidence of successful physical execution.
- Teacher judgments and declaration matching do not establish empirical improvement. Report interface conformance, declared fitness, and observed effects separately.
- Plugin fiber lifecycle assumes a single asyncio loop; multi-threaded lifecycle management would need a guarded generation counter.
- Journeys replay deterministically only with memory integration and copilot disabled; live runs vary with ambient signals.
- LeapBoard's device pages depend on declared channels; an undeclared peripheral is not shown.
- Hardware documentation is board-neutral on purpose: a specific workcell's host, network, and serial details belong in its own declarations, not here.

## Where this page comes from

The architecture explanations are adapted from the system architecture wiki baseline `v0.0.3`, including its updated three-chain Learn & Evolve section, and checked against the committed source revision above. The wiki's historical code-baseline label is not a release identifier for the website. Uncommitted local runtime experiments are excluded from the source pin.

Every claim links to the file that owns it. When the snapshot moves, update `data/implementation.yaml` and re-run the build; the `source` footers re-point automatically. Source checks establish implementation coverage, not benchmark performance or live device qualification.

{{< source "src/leapflow/config.py" "src/leapflow/version.py" "pyproject.toml" "src/leapflow/learning/media_import.py" "src/leapflow/learning/plugin_trust.py" "src/leapflow/hardware/trust.py" "src/leapflow/evolution/teacher_worker.py" >}}
