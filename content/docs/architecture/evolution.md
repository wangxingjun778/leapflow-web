---
title: Learning and Evolution
weight: 6
---

Learn & Evolve connects observed practice to reusable skills, retained knowledge, and governed capability changes. The architecture has three responsibility chains with different inputs and lifecycles. A finite media import is an explicit operation; retrospective evaluation runs at a session boundary; plugin evolution is opt-in.

{{< diagram name="learn-evolve" wide="true" alt="Three chains: demonstration evidence becomes a draft; execution events become reviewed knowledge; unmet requirements become governed changes with effect verification." caption="Three responsibility chains adapted from the system architecture wiki. Each chain has its own trigger; the diagram does not imply that every import changes a plugin." >}}

## Demonstration learning

`learn_from_media`, `/teach import`, and `leap teach --from-video` share `FiniteMediaImporter`. They admit and analyze existing media within the caller's evidence scope and a finite acquisition and analysis budget. Importing starts neither a live recorder nor a physical action.

| Stage | Implementation | Result and boundary |
|---|---|---|
| Acquire evidence | `learning/media_import.py`, `learning/media_evidence.py` | Admitted source identity, time interval, owned bytes, and immutable manifest; references do not grant access |
| Understand and assess | `learning/media_analysis.py`, `learning/learnability.py` | Intent, roles, state transitions, lessons, evidence coverage, and novelty; bounded reinspection can refine uncertain intervals |
| Align capabilities | `learning/flow_alignment.py` | Correspondence to the current catalog and declared workcell topology; capability chains, verification conditions, adaptations, and unresolved requirements |
| Publish a draft | `learning/media_draft.py`, `learning/task_artifact.py` | Digest-bound `SKILL.md` and `task.json`, validated together; new skills enter at `DRAFT` |

Visual understanding and alignment reuse the configured primary multimodal model. Media is materialized according to the model's declared image or video capability; image-input models receive bounded frames. Provider qualification, privacy consent, and context and output budgets still apply.

### Evidence quality and result branches

Imported media reuses its structured understanding for assessment; live recording retains its separate progressive assessment path. `LEARN`, `ASK`, and `SKIP` describe whether to retain a reusable contribution, request clarification, or avoid redundant learning.

| Result | Interpretation | Next step |
|---|---|---|
| Retained evidence | Coverage, value, or service eligibility does not yet support publication | Inspect the stated limitations; supplement or revalidate within the same scope |
| Alignment advice | Historical behavior has a supported correspondence to declared capabilities | Resolve missing current conditions; alignment is advisory |
| New skill draft | A supported procedure has consistent skill and task artifacts | Review the draft and its uncertainty before supervised use |
| Existing-skill revision proposal | A contribution is bound to the current document digest | Review before applying; re-evaluate if the target revision changes |
| Reinforcement / no-op | The inspected evidence adds no new procedure to the selected skill | Retain the assessment without duplicating the skill or inventing success |

A recoverable analysis or refinement limitation can preserve completed understanding and yield a draft or a clarification. Missing observations remain undeclared; the system does not infer unobserved force, calibrated motion, or task success from a video. Invalid evidence references, ownership violations, and ineligible model access still refuse the affected operation. Some partial drafts require explicit acceptance.

Historical states describe the demonstration. Device declarations describe available operations. Fresh observations describe the current scene. These evidence classes remain separate: a historical endpoint cannot satisfy a current execution postcondition.

## Execution feedback

`ActionRecorder` retains action-start, completion, and failure events on the online path. At a learning boundary, `SessionFinalizer` seals the new action and environment window for an explicitly named session and queues a durable teacher task. Workspace, session identity, and evidence window stay bound together.

| Stage | Implementation | Result |
|---|---|---|
| Record execution | `evolution/action_recorder.py`, `engine/learning_bridge.py` | Tool events and, where available, bridged `PhysicalEpisode` state, outcomes, and evidence references |
| Seal the session | `evolution/session_finalizer.py` | A durable evaluation job over the retained event window |
| Evaluate retrospectively | `evolution/teacher_worker.py`, `world_model/trajectory_grader.py` | Step judgments, knowledge, revision advice, and capability-acquisition hypotheses |
| Feed back knowledge | `storage/distilled_knowledge_store.py`, `learning/document_revision.py` | Retained knowledge and pending document revisions; capability hypotheses undergo live resolution |

The teacher has hindsight: it can inspect the retained trajectory and outcome, while the acting agent had only its execution-time observations. Step judgments distinguish `optimal`, `acceptable`, `suboptimal`, and `harmful`. They are model assessments, not independent measurements of physical success or automatic parameter updates.

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

This finalizes new evidence for that session and reports durable work. Disabling `evolution.enabled` prevents structural evolution; it does not equate to disabling all evaluation and knowledge retention. Availability still depends on configured services and retained evidence.

### Physical demonstrations and datasets

`episode.record` is a separate node skill for recording teleoperation evidence. Its motion surface is read-only, but its run holds the workcell's device lease and requires `CONSENT_EACH_RUN`. Recording itself issues no actuator commands.

`hw_skill_label` records verification of a completed run. `LearningBridge` can persist `PhysicalEpisode` records in DuckDB with a default 90-day retention. Raw demonstration datasets and these summarized attempt records have different lifecycles.

`robot/episode_export.py` exports Parquet and MP4 where optional dependencies are present, with JSON and individual-frame fallbacks. Training belongs to a separate offline pipeline. Dataset export is not a prerequisite for the durable teacher, which consumes session events directly.

## Capability evolution

Environment deltas, tool failures, and teacher hypotheses provide candidate evidence. A validated, task-relevant need becomes a `CapabilityRequirement`; live resolution determines whether an existing capability already satisfies it.

| Verdict | Meaning | Capability consequence |
|---|---|---|
| `absorb` | Current mechanisms cover the change | Retain knowledge; no change to the capability set |
| `rebind` | Another installed capability meets the need | Reuse it; selection preferences may change |
| `acquire` | No available capability meets the typed task requirement | Propose a candidate through governance |
| `escalate` | Human choice, credentials, scope, or policy action is needed | Request intervention; no autonomous mutation |

Every verdict may carry knowledge. An `EvolutionIntent` is an acquisition hypothesis; an `EvolutionTrace` records what actually happened.

```bash
leap config set evolution.enabled true
```

Enabling evolution permits the governed proposal path. `AdaptivePluginLoop` organizes plans, policy, applicable validation, and approval. `LifecycleGovernor` and plugin lifecycle machinery own the actual mutation; new generated capabilities enter at `DRAFT`. Enabling the feature grants no execution exemption.

### Resolution before acquisition

A classified environment signal carries redacted provenance and becomes a capability requirement only when relevant to the active task. That requirement is resolved against the live catalog first. A satisfiable requirement is a recorded no-op; an unmet task-critical requirement follows the typed capability-unavailable path. No environment change creates a duplicate capability because it was observed.

### Environment is not authority

Environment sources, fault injection, and harness adapters are discoverable plugins that drive production seams. They must not register tools directly, hand-write observation records, impersonate approval, or introduce a parallel mutation path. Synthetic signals are enabled only in an experiment profile.

### Durable causality

`EvolutionLedger` associates retained observations and decisions with requirements, resolution, policy, approval, plugin/version changes, and subsequent effects. `EvolutionTrace` holds atomic facts; `EvolutionEpisode` provides a readable causal account. No-op, rejection, failure, isolation, and unverified outcomes remain queryable.

### Verify effects and close the lifecycle

`CapabilityEffectVerifier` compares expected and observed effects. `CoevolutionSweep` organizes deferred verification, isolation governance, proposal expiry, and artifact reclamation. A proposal must be resolved, expired, isolated, or retained with a reason.

Report validation at the level actually established:

- `CONFORMANCE`: interface compliance.
- `DECLARED_FITNESS`: the declaration matches the requirement.
- `OBSERVED_EFFECT`: an observed result supports effectiveness.

An installed plugin or a closed observation is not, by itself, observed task improvement. Live trust is reported independently.

## Trust lifecycle

| Level | Meaning |
|---|---|
| `DRAFT` | New or unproven; governed use and applicable sandbox policy |
| `CANDIDATE` | Some observed success |
| `VERIFIED` | Consecutive successes |
| `PRODUCTION` | Sustained success; eligible for approval exemptions |

Promotion requires consecutive successes; demotion follows consecutive failures. An internal defect freezes the plugin until an explicit `unfreeze()` resets it to `DRAFT` for renewed probation.

Plugin trust, `SkillTier`, `SkillEvolutionPolicy`, hardware-channel trust, and `FiberState` serve different boundaries. An active fiber is an operational instance; a skill tier describes maturity; neither authorizes physical writes. Hardware trust is per `(device_id, channel_id)` and starts at `UNTRUSTED`. Reversible, sufficiently trusted channels may qualify for exemptions under the active policy; irreversible actions and a skill's independent consent requirements remain governed.

## Plugin self-management

The agent manages its own plugins at runtime: `plugin_list`, `plugin_status`, `plugin_plan`, `plugin_reload`, `plugin_enable`, `plugin_disable`, `plugin_generate`. Management mutations follow high-risk approval policy, with a specific reload exemption for `PRODUCTION` trust. Third-party plugins use the applicable subprocess sandbox policy. Marketplace plugins are Ed25519-signature verified when trusted keys are configured.

For a practical import workflow, see [Teaching and Reusing Skills](../../guide/skills/). The [Learn & Evolve technical blog](../../../blog/learn-evolve/) explains the methodology and evaluation limits.

{{< source "src/leapflow/learning/media_import.py" "src/leapflow/learning/media_analysis.py" "src/leapflow/learning/flow_alignment.py" "src/leapflow/learning/task_artifact.py" "src/leapflow/evolution/session_finalizer.py" "src/leapflow/learning/physical_episode.py" "src/leapflow/hardware/skills/builtin/episode.py" "src/leapflow/robot/episode_export.py" "src/leapflow/evolution/teacher_worker.py" "src/leapflow/world_model/trajectory_grader.py" "src/leapflow/plugins/adaptive_loop.py" "src/leapflow/learning/capability_effect_verifier.py" "src/leapflow/evolution/ledger.py" "src/leapflow/learning/plugin_trust.py" >}}
