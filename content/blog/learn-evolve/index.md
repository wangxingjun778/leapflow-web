---
title: 'Learn & Evolve: turning experience into accountable capability'
summary: 'A technical account of how LeapFlow connects demonstration learning, retrospective execution feedback, and governed capability evolution through evidence-linked artifacts.'
date: '2026-12-09'
authors: [LeapFlow Team]
categories: [Research]
tags: [learning, evolution, skills, physical-ai, evidence]
cover:
  image: 'cover.svg'
  alt: 'Three independent paths converge on an evidence-linked capability, with a return path for observed feedback.'
---

An agent can complete a task without retaining a useful explanation of how it succeeded. It can also save a plausible procedure without establishing that the procedure will work in a different environment. Connecting these two activities requires more than additional memory: it requires a way to relate observations, proposed procedures, actual attempts, and subsequent changes.

Learn & Evolve is LeapFlow's infrastructure for that connection. It organizes experience into three responsibility chains: **demonstration learning**, **execution feedback**, and **capability evolution**. Demonstrations can become evidence-linked skill drafts. Attempted executions can become retrospective knowledge and reviewed revisions. Validated capability requirements can lead to reuse or governed changes, followed by effect verification.

This report describes the implemented method and its boundaries. It does not present a benchmark result or claim sustained recursive improvement. Implementation availability, artifact quality, and measured task improvement are separate questions.

## Three chains, three questions

Experience arrives under different information conditions. A recording documents what another actor did. An execution trace documents what the agent attempted. An environmental delta documents a change that may affect an active task. Each supports a different question:

| Chain | Question | Primary output |
|---|---|---|
| Demonstration learning | What reusable procedure does the evidence support? | A draft, a revision proposal, or a reason to retain evidence without publication |
| Execution feedback | What should later attempts retain from this attempt? | Retrospective judgments, knowledge, and reviewed improvement proposals |
| Capability evolution | Does the current catalog meet the need, and did an authorized change help? | Reuse, escalation, or a governed change with a causal record |

The chains share evidence and governance boundaries, while keeping their triggers and lifecycles distinct. Importing a video initiates a finite learning operation. It does not start a robot or automatically install a plugin. A teacher evaluates a retained session window. A capability proposal proceeds only after task relevance and live resolution have been established.

{{< diagram name="learn-evolve" wide="true" alt="Demonstration learning: admitted media, understand and align, draft or review. Execution feedback: action events, sealed window and teacher, retained knowledge or revisions. Capability evolution: validated need, live resolution and governance, verify effects and close lifecycle." caption="Figure 1. Three responsibility chains. Arrows show processing within each chain; the rows have independent triggers. Retained evidence, no-op, refusal, and unresolved outcomes are valid branches." >}}

## Learning a procedure from a demonstration

Consider an illustrative recording in which an operator transfers a component between two supports. The visible sequence can establish an ordering and some object-state relations. It may leave grip force, contact geometry, occluded intervals, or the correspondence to a particular robot unresolved. The useful learning target is a procedure with those distinctions preserved.

### Admit and inspect finite evidence

`learn_from_media`, `/teach import`, and `leap teach --from-video` enter the same `FiniteMediaImporter` operation. Sources are admitted under the caller's scope, materialized into owned evidence, and analyzed within finite acquisition and model budgets. Source identity, inspected intervals, and omitted coverage remain associated with the result.

The configured primary multimodal model performs visual understanding and, when requested and available, capability alignment. Materialization follows its declared input capabilities: an image-input model receives bounded frames. This makes coverage a property of the evidence actually inspected. A fluent account of the recording cannot fill an interval that was never observed.

For example:

```bash
leap teach --from-video ./component-transfer.mp4 \
  --goal "Document the demonstrated component transfer" \
  --skill component-transfer
```

This command requests learning from existing media. It issues no actuator commands. A declared workcell can be supplied with `--workcell` for advisory alignment; current execution conditions still need their own evidence.

### Preserve meaning and uncertainty

Structured understanding separates intent, actors, manipulated subjects, state transitions, and reusable lessons. Assessment considers evidence coverage and contribution relative to existing skills. Bounded reinspection can resolve an uncertain interval or attribution, while completed evidence remains available when an advisory stage cannot finish.

For the transfer example, a supported sequence might describe a component as supported, then held, then supported at a destination. An unseen endpoint remains undeclared. The system should not convert that absence into an observed placement, calibrated motion, or successful current execution.

Novelty also needs attribution. Re-importing equivalent evidence can produce a reinforcement/no-op outcome with the skill and its trust unchanged. A supported correction to an existing procedure becomes a revision proposal bound to the target document's digest. This preserves the distinction between new knowledge, corroboration, and disagreement.

### Align before supervised use

Alignment relates the historical procedure to the live catalog and declared workcell topology. It can identify relevant capability chains, parameter bindings, verification conditions, adaptations, and unresolved requirements. Alignment itself does not call hardware.

Three evidence classes matter here:

- **Historical observations** establish what the recording shows.
- **Capability declarations** establish which operations are declared available.
- **Fresh observations** establish relevant conditions in the current environment.

A declaration that an arm can grasp does not establish that the current object is graspable. A historical image of a completed transfer does not establish that a later attempt reached its destination. Keeping these classes separate gives the draft useful guidance without granting it execution authority.

{{< diagram name="learning-evidence" wide="true" alt="Historical media answers what was demonstrated; declared capabilities answer what operations are available; fresh observations answer what is true now. Their joint contribution supports a reviewed task whose current postconditions require verification." caption="Figure 2. Evidence has a role and a time. Historical states support a learned account; declarations support capability matching; fresh observations support current checks. None substitutes for the other two." >}}

### Publish a reviewable artifact

A new media-derived skill is published at `DRAFT` as a jointly validated, digest-bound pair: `SKILL.md` and `task.json`. The document presents the learned procedure and limitations; the task artifact preserves structured conditions and evidence references. Their association makes later consultation and validation sensitive to the exact artifact revision.

Publication is conditional. The operation can retain evidence, request clarification, produce alignment advice, save a supported draft, propose a reviewed correction, or conclude that no new skill is needed. A partial draft communicates its remaining uncertainty. Saving an artifact establishes neither physical readiness nor observed success.

## Learning from the agent's own attempts

Demonstrations provide a starting procedure. Attempted execution exposes the states the agent actually encountered, including mistakes and recovery decisions. LeapFlow retains that experience through an execution-feedback chain.

`ActionRecorder` records action-start, completion, and failure facts with a lightweight online path. Where available, `LearningBridge` adds summarized physical-attempt records with state, outcomes, and evidence references. `SessionFinalizer` seals a new action and environment window for an explicitly named session and queues durable teacher work. Session identity, workspace, and the evaluated window remain associated.

The durable worker evaluates retained events through `TrajectoryGrader`. Step judgments distinguish `optimal`, `acceptable`, `suboptimal`, and `harmful`, with improvement advice and capability hypotheses. Resulting knowledge can enter a retained projection; document improvements pass through reviewed revision proposals.

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

This runs the learning boundary for the named session and reports durable work. Structural evolution remains separately controlled by `evolution.enabled`. Evaluation depends on retained evidence and eligible model services.

### Retrospective information changes the interpretation

The teacher sees the retained trajectory and outcome. The acting agent saw execution-time observations. This asymmetry is useful for locating a missed check or an avoidable branch, but it also requires care: hindsight can make a decision look obvious even when the relevant evidence was unavailable at the time.

The connection to [on-policy distillation](https://thinkingmachines.ai/blog/on-policy-distillation/) is methodological: feedback on an agent's own visited states can address errors that demonstrations do not cover. The training method described there uses teacher probabilities and parameter updates. LeapFlow's chain currently retains structured judgments, knowledge, and revision proposals; it does not implement that optimization procedure through teacher evaluation alone.

Teacher assessments therefore need independent outcome evidence. In the transfer example, a recommendation to check destination occupancy is a hypothesis about a better procedure. Its usefulness must be tested in subsequent attempts with current observations and a defined success criterion.

### Physical datasets have a separate purpose

Teleoperation recording provides an additional branch. The node skill `episode.record` observes operator-driven motion without issuing actuator commands. Its run nevertheless holds a workcell lease and requires operator consent, because recording and concurrent execution must have clear ownership.

Completed runs can be labeled through `hw_skill_label`. Raw demonstrations can be exported by `episode_export` for an independent offline training pipeline, using Parquet and MP4 when the optional dependencies are present, with JSON and individual-frame fallbacks.

These datasets and summarized `PhysicalEpisode` records have different owners and lifecycles. Export is not a prerequisite for the durable teacher, which consumes retained session events directly. LeapFlow provides recording and export infrastructure; offline policy training remains a separate activity.

## Evolving capability with a causal record

A failed attempt may expose a missing operation. An environment change may remove an affordance. A teacher may suggest a capability that would improve a procedure. These are candidate evidence, with task relevance and validity still to establish.

A validated need becomes a typed `CapabilityRequirement`. The next operation is **live catalog resolution**. If an installed capability already satisfies it, the result is reuse or a recorded no-op. Acquisition is reserved for an unmet need.

The four-valued adaptation vocabulary makes this distinction explicit:

| Verdict | Consequence |
|---|---|
| `absorb` | Retain knowledge; existing mechanisms cover the change |
| `rebind` | Select an already installed capability |
| `acquire` | Propose a missing capability through governance |
| `escalate` | Seek human choice, credentials, scope, or policy action |

For an applicable acquisition, `AdaptivePluginLoop` organizes planning, policy, validation, and approval. Lifecycle governance owns the actual change. Generated capabilities begin at `DRAFT`; later evidence determines trust and lifecycle outcomes. An `EvolutionIntent` expresses the hypothesis. An `EvolutionTrace` records the facts of what happened.

Effect verification then asks whether the change addressed the need. `CapabilityEffectVerifier` compares expected and observed effects, while deferred sweeps organize verification, isolation, expiry, and artifact reclamation. Rejected proposals and unused artifacts require explicit resolution or a reason for retention.

The causal ledger associates source evidence, requirements, resolution, decisions, changes, and subsequent effects. No-op, refusal, failure, and unresolved outcomes remain meaningful records. They let an operator distinguish a framework that correctly stayed unchanged from one that lost its feedback path.

## What the architecture makes possible

The implemented chain offers five practical properties:

1. **A shared learning operation across entry points.** CLI, TUI, and tool callers reuse the finite importer, with common scope and budget semantics.
2. **Artifacts that retain their evidential basis.** Drafts preserve provenance, coverage, uncertainty, and revision-bound references alongside the procedure.
3. **Durable retrospective work.** Evaluation is queued at a learning boundary, keeping extended teacher work off the online action path.
4. **Reuse before structural change.** Live resolution can satisfy a need without adding another capability.
5. **Inspectable lifecycle outcomes.** Trust and causal records distinguish a proposed improvement from an installed, observed, and retained effect.

These properties support research into Physical Recursive Self-Improvement by making experience and adaptation inspectable. They do not establish that repeated cycles monotonically improve performance.

Trust also has several scopes. Plugin trust follows `DRAFT → CANDIDATE → VERIFIED → PRODUCTION` on consecutive successes, with demotion on consecutive failures. An internal defect freezes the plugin until explicit reset to `DRAFT`. Skill maturity, hardware-channel trust, and plugin-instance lifecycle remain independent; a maturity label does not authorize physical writes or replace a skill's consent requirements.

## Evaluating improvement

An evaluation should report three levels separately:

| Level | Supported conclusion | Still needed |
|---|---|---|
| `CONFORMANCE` | The artifact or plugin satisfies an interface contract | Task-specific suitability |
| `DECLARED_FITNESS` | Declared capabilities match the requirement | Evidence from actual use |
| `OBSERVED_EFFECT` | Observed results support the expected effect | Repetition, generalization, and independent checks |

A credible next study would hold the base model, initial capability catalog, and governance policy fixed, compare attempts with and without retained feedback, and predefine success, intervention, and side-effect criteria. Trials should include changed conditions and held-out demonstrations. Reports should separate failed imports, incomplete drafts, rejected changes, and completed executions, alongside model cost and latency. Ablations could isolate demonstration drafts, retrospective knowledge, and capability evolution to identify which contribution changed the outcome.

Remaining limitations include sparse visual coverage, unobserved mechanics, current-scene grounding, teacher error, and dependence on services and workcell qualification. Positive teacher judgments can reinforce a mistaken account if independent checks are weak. A reviewed revision can also improve one context while reducing transfer to another. Both are reasons to preserve uncertainty and compare subsequent observed outcomes.

## From experience to an auditable hypothesis

Learn & Evolve connects evidence to a procedure, an attempt to retrospective feedback, and an unmet requirement to a governed change. Each transition has a specific owner and a result that can remain incomplete. This creates a concrete basis for testing whether experience improves later behavior—and for explaining cases where it does not.

For implementation and usage details, see [Learning and Evolution](../../docs/architecture/evolution/), [Teaching and Reusing Skills](../../docs/guide/skills/), and [Implementation Status](../../docs/reference/implementation-status/). This account follows the updated system architecture wiki `v0.0.3` and the committed source baseline linked below. Local, uncommitted runtime experiments and previously recorded live runs are outside the evidential basis of this report.

### References and implementation evidence

- Thinking Machines Lab. [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/). Related methodology for teacher feedback on student-visited states; its parameter-training results are not LeapFlow results.
- LeapFlow. [Learning and Evolution](../../docs/architecture/evolution/) and [Lifecycle and Trust](../../docs/extending/lifecycle/). Contracts, result branches, and governance boundaries.

{{< source "src/leapflow/learning/media_import.py" "src/leapflow/learning/media_analysis.py" "src/leapflow/learning/flow_alignment.py" "src/leapflow/learning/media_draft.py" "src/leapflow/learning/task_artifact.py" "src/leapflow/evolution/action_recorder.py" "src/leapflow/evolution/session_finalizer.py" "src/leapflow/evolution/teacher_worker.py" "src/leapflow/world_model/trajectory_grader.py" "src/leapflow/learning/document_revision.py" "src/leapflow/hardware/skills/builtin/episode.py" "src/leapflow/hardware/skill_tools.py" "src/leapflow/robot/episode_export.py" "src/leapflow/learning/plugin_trust.py" "src/leapflow/plugins/capability_resolver.py" "src/leapflow/plugins/adaptive_loop.py" "src/leapflow/learning/capability_effect_verifier.py" "src/leapflow/evolution/ledger.py" >}}
