---
title: 'Learn & Evolve: turning experience into accountable capability'
summary: 'How evidence-linked skills support task-semantic execution, retrospective feedback, and governed capability evolution across changing environments.'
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

This report develops the method through an illustrative transfer task, explains how a learned procedure can guide execution in a different embodiment, then examines the evidence needed to evaluate improvement. The execution formulation is methodological: it is not a claim that every planning step described here is implemented or experimentally validated. The example is explanatory; no measured performance result is claimed. Available functionality, artifact quality, and task improvement are separate questions.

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

The tool `learn_from_media`, the TUI command `/teach import`, and `leap teach --from-video` use the same finite learning workflow. Sources are admitted under the caller's scope, materialized into owned evidence, and analyzed within finite acquisition and model budgets. Source identity, inspected intervals, and omitted coverage remain associated with the result.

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

## Executing a learned skill through task semantics

A learned procedure supplies a task hypothesis and evidence about how another actor realized it. Execution must relate that hypothesis to the current subject, environment, available operations, and observed effects. The central modeling choice is to preserve **task-required states, effects, and ordering** across embodiments. Motion and timing can change within the task's requirements.

The following formulation describes approximate, task-conditioned plan search. It concerns inference and action selection; it assumes no online parameter training, differentiable controller, or globally optimal solution.

### Represent the task as obligations over states

A task can be expressed as roles, state relations, required transitions, and ordering constraints. In the component-transfer example, the subject begins supported, becomes carried, and ends supported at the specified destination. If the task includes showing the component before placement, that intermediate obligation belongs in the representation even when the final scene looks unchanged.

| Element | What it represents | Transfer example |
|---|---|---|
| Roles and bindings | Who or what participates in this invocation | Subject, manipulating actor, starting support, destination |
| State relations | Task-relevant relations between participants | Supported by a surface; carried by the actor |
| Required effects | Changes the task asks execution to establish | Acquire the subject, present it when required, place it |
| Ordering and dependencies | Which obligations precede others | Establish carriage before presentation or transport |
| Conditions and evidence | What would establish a required state | An applicable observation or measurement of the resulting relation |
| Constraints and preferences | Required limits and explicitly requested choices | Permitted region; orientation or timing only when specified |

The reviewed task and its procedural narrative form one interpretation. Planning should preserve their conditions and uncertainty without silently adding requirements or rewriting the learned artifact. Missing evidence can remain an explicit gap in a useful draft or plan. A required measured condition still needs an appropriate measurement before it can be reported as satisfied.

### Ground roles in the current environment

Let `T` denote the reviewed task and invocation bindings, `R` the authorized historical transitions and selected references, `Oₜ` the available observations and execution evidence at time `t`, and `P` an eligible short continuation. A correspondence `φ` maps demonstrated roles and semantic phases to current roles and conditions.

This correspondence permits cross-embodiment transfer. A human hand and a robot gripper may realize the same task-relevant carrying relation through different motions. Their correspondence remains conditional on the required effect: a gripper unable to produce a specified contact relation is not equivalent merely because it can approach the object.

Historical appearance, camera viewpoint, image coordinates, incidental timing, and joint paths need not be reproduced unless the task explicitly requires them. Current geometry comes from applicable live observations and calibration. A demonstrated pixel location supplies no robot-space target, and an occluded contact supplies no measured force.

Bindings also define what relative instructions mean. For a task that asks to return the subject to its starting support, “starting” refers to the baseline established for the current invocation. That binding must remain associated with its initial evidence during the attempt; redefining it from a later scene would change the task. Reuse after a session interruption requires re-establishing current conditions rather than treating an old image as fresh.

### Compare continuations by task meaning

A conceptual selection objective is a lexicographically ordered tuple:

`(P*, φ*) = argminₗₑₓ (E_task, E_transition, E_preferences, C_equivalent)`

Here, lexicographic ordering means that an earlier criterion has priority over a later one. The expression defines a comparison principle, not a numerical loss computed from model confidence.

1. **Whole-task consistency, `E_task`.** Prefer a continuation consistent with required outcomes, their ordering, and remaining obligations. A plan that reaches the final support while skipping a required presentation is deficient even if its endpoint looks correct.
2. **Next-effect consistency, `E_transition`.** Compare how eligible alternatives could establish the next needed semantic effect, retaining whether the historical account is observed, inferred, or unresolved.
3. **Declared preferences, `E_preferences`.** Compare only preferences specified by the task or user. This criterion is absent when none are declared.
4. **Economy among equivalents, `C_equivalent`.** Among outcome-equivalent alternatives, use available plan facts to prefer an economical continuation. Do not invent weighted costs to manufacture a ranking.

The feasible alternatives remain constrained by actual capability declarations, dependencies, validated physical plans, and applicable execution controls. A short prefix is evaluated for its next effect and preservation of future obligations; it need not complete the whole task within its horizon. Unknown consequences stay unknown. They must not be assigned zero mismatch or relabeled as success.

Several familiar objectives answer different questions:

| Objective | Limitation for this transfer problem |
|---|---|
| Pixel or frame similarity | Viewpoint, lighting, and embodiment can dominate the score while required effects are missed |
| Joint-trajectory or action imitation | Human and robot action spaces need not correspond; video alone supplies no robot expert policy |
| Token likelihood or uncalibrated model scores | These do not establish probabilities of physical task success |
| Semantic outcome likelihood or distribution divergence | These require a justified, calibrated outcome model and compatible distributions |

Task-conditioned ordinal comparison can guide inference without claiming those unavailable probabilities. It provides a reasoned choice among eligible alternatives, with uncertainty exposed. It does not justify converting advisory scores into probabilities or new approval thresholds.

### Present the evidence needed for the next decision

Useful execution context combines the whole-task obligations, the next relevant transition, the roles already grounded, and the observations actually available. Historical references should follow explicit transition attribution and dependency order. Time within one recording does not order events from unrelated recordings.

When visual evidence is available and authorized, labeled historical views can clarify the demonstrated before/after relation alongside an applicable current view. A reduced contact sheet supports semantic comparison; it is not a metrology source. Live images retain their capture identity, time, coordinate mapping, and relationship to any depth measurement. Re-presenting an image does not make it a new observation.

Limited visual context calls for explicit degradation: preserve essential obligations and qualified textual states, identify omitted detail, and retain access to further evidence when needed. Missing historical frames or an unavailable advisory comparison need not block ordinary planning. They also cannot establish a physical checkpoint. Observation and measurement requirements remain owned by the operation that needs them.

### Act at meaningful boundaries, then reconsider

The execution pattern is: **ground the task → choose a short continuation → validate and authorize the physical plan → execute a meaningful effect → observe and verify → reconsider the remaining obligations**.

For the transfer example, an illustrative progression is:

| Boundary | Decision to ground in current evidence | What must remain distinct |
|---|---|---|
| Acquire the subject | Identify the current subject and an eligible means of establishing carriage | A commanded close or completed movement does not establish a secure hold |
| Present or transport | Preserve any required display relation and the later placement obligation | Visual resemblance does not establish every required contact or metric condition |
| Place or return | Use the invocation-bound destination and check the resulting support relation | A return command does not establish release, placement, or full-task completion |

These are semantic boundaries, not instructions to request a model call, camera frame, or approval after every motor command. Lower-level capabilities can realize an observation-sensitive effect atomically. Planning then incorporates returned evidence and chooses the next continuation in the same decision loop.

Progress has several meanings: a selected stage is reasoning focus; a committed action is an execution fact; a model's visual phase estimate is advisory; a verified condition is evidence about task satisfaction. Only the last can support the corresponding completion claim under its declared evidence rules. Numerical conditions require qualified measurements, not visual confidence.

Existing consent, permits, leases, calibration, and plan validation retain their scopes. An applicable grant need not be requested again; learning permission supplies no blanket authority for subsequent actuation. If an effect is partial or uncertain, first establish what happened and follow the applicable recovery path. Blindly repeating the action would confuse an unknown result with an absent one.

### Close the attempt against the whole task

The expected result is an attempt whose actions and observations can be related to the reviewed obligations. Completion requires evidence for the required terminal and intermediate conditions. An identical initial and final image cannot establish that a required pickup and presentation occurred between them.

A task can remain incomplete because a required effect is unavailable, an observation is missing, or the observed result contradicts the intended transition. Report those cases separately from a planning preference or a favorable model judgment. Preserve the attempted continuation, observed effects, remaining obligations, and any intervention so retrospective evaluation has a concrete subject.

This formulation supplies a bridge from a learned procedure to an accountable attempt. Sparse evidence and approximate reasoning still limit transfer; physical success and generalization require qualified outcomes from actual use.

## Learning from the agent's own attempts

Demonstrations provide a starting procedure; task-semantic execution turns it into an attempt with observable obligations. Attempted execution exposes the states the agent actually encountered, including mistakes and recovery decisions. LeapFlow retains that experience through an execution-feedback chain.

The execution-feedback workflow retains action starts, completions, failures, and available physical-attempt observations. At a learning boundary, new evidence from a named session is sealed into a durable evaluation window. Session identity, workspace, and the evaluated window remain associated, so feedback can be interpreted against the attempt that produced it.

Retrospective evaluation assigns step judgments such as `optimal`, `acceptable`, `suboptimal`, and `harmful`, together with improvement advice and capability hypotheses. Useful knowledge can be retained for later tasks; document changes remain reviewable revision proposals.

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

This runs the learning boundary for the named session and reports durable work. Structural evolution remains separately controlled by `evolution.enabled`. Evaluation depends on retained evidence and eligible model services.

### Retrospective information changes the interpretation

The teacher sees the retained trajectory and outcome. The acting agent saw execution-time observations. This asymmetry is useful for locating a missed check or an avoidable branch, but it also requires care: hindsight can make a decision look obvious even when the relevant evidence was unavailable at the time.

Feedback on states encountered during the agent's own attempts can identify errors absent from the original demonstration. In this workflow, the feedback is retained as structured judgments, knowledge, and revision proposals. Model parameter training remains a separate activity.

Teacher assessments therefore need independent outcome evidence. In the transfer example, a recommendation to check destination occupancy is a hypothesis about a better procedure. Its usefulness must be tested in subsequent attempts with current observations and a defined success criterion.

### Physical datasets have a separate purpose

Teleoperation recording provides an additional branch. The node skill `episode.record` observes operator-driven motion without issuing actuator commands. Its run nevertheless holds a workcell lease and requires operator consent, because recording and concurrent execution must have clear ownership.

Completed runs can be labeled through `hw_skill_label`. Raw demonstration export supports an independent offline training pipeline; available formats depend on installed dependencies.

Raw datasets and summarized attempt records have different retention and review lifecycles. Export is not a prerequisite for the durable teacher, which consumes retained session events directly. LeapFlow provides recording and export infrastructure; offline policy training remains a separate activity.

## Evolving capability with a causal record

A failed attempt may expose a missing operation. An environment change may remove an affordance. A teacher may suggest a capability that would improve a procedure. These are candidate evidence, with task relevance and validity still to establish.

A validated need is expressed as a capability requirement with explicit task constraints. The next operation is **live catalog resolution**. If an installed capability already satisfies it, the result is reuse or a recorded no-op. Acquisition is reserved for an unmet need.

The four-valued adaptation vocabulary makes this distinction explicit:

| Verdict | Consequence |
|---|---|
| `absorb` | Retain knowledge; existing mechanisms cover the change |
| `rebind` | Select an already installed capability |
| `acquire` | Propose a missing capability through governance |
| `escalate` | Seek human choice, credentials, scope, or policy action |

An applicable acquisition proceeds through planning, policy checks, validation, and approval. Lifecycle governance controls the actual change. Generated capabilities begin at `DRAFT`; later evidence determines trust and retention. The proposed improvement is recorded as a hypothesis, separately from the facts of the change.

Effect verification then compares expected and observed outcomes to determine whether the change addressed the need. Deferred review handles unresolved verification, isolation, expiry, and retirement. Rejected proposals and unused artifacts require explicit resolution or a reason for retention.

The causal ledger associates source evidence, requirements, resolution, decisions, changes, and subsequent effects. No-op, refusal, failure, and unresolved outcomes remain meaningful records. They let an operator distinguish a framework that correctly stayed unchanged from one that lost its feedback path.

## What the architecture makes possible

The workflow offers five practical properties:

1. **A shared learning operation across entry points.** CLI, TUI, and tool callers share finite acquisition, scope, and analysis limits.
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
| Interface conformance | The artifact or plugin satisfies an interface contract | Task-specific suitability |
| Declared suitability | Declared capabilities match the requirement | Evidence from actual use |
| Observed effect | Observed results support the expected effect | Repetition, generalization, and independent checks |

A credible next study would hold the base model, initial capability catalog, and governance policy fixed, compare attempts with and without retained feedback, and predefine success, intervention, and side-effect criteria. Trials should include changed conditions and held-out demonstrations. Reports should separate failed imports, incomplete drafts, rejected changes, and completed executions, alongside model cost and latency. Ablations could isolate demonstration drafts, retrospective knowledge, and capability evolution to identify which contribution changed the outcome.

For task-semantic execution, additional comparisons should isolate preservation of whole-task obligations, grounded role bindings, and historical reference visibility. Vary viewpoint and embodiment while holding required effects fixed, and include tasks whose initial and final scenes are alike but whose intermediate obligations differ. Measure qualified completion of those obligations, unresolved outcomes, interventions, and evidence actually presented, alongside observation cost and planning overhead. Better image similarity or a higher advisory rank alone is not an improvement in task success.

Remaining limitations include sparse visual coverage, unobserved mechanics, current-scene grounding, teacher error, and dependence on services and workcell qualification. Positive teacher judgments can reinforce a mistaken account if independent checks are weak. A reviewed revision can also improve one context while reducing transfer to another. Both are reasons to preserve uncertainty and compare subsequent observed outcomes.

## From experience to an auditable hypothesis

Learn & Evolve connects evidence to a procedure, a grounded procedure to an observable attempt, an attempt to retrospective feedback, and an unmet requirement to a governed change. Each transition has a specific evidential and governance scope and a result that can remain incomplete. Task semantics identify what must survive adaptation; current observations determine what the attempt actually established. This creates a concrete basis for testing whether experience improves later behavior—and for explaining cases where it does not.

## Put the method into practice

Begin with [Teaching and Reusing Skills](../../docs/guide/skills/) to import a scoped demonstration, inspect its result, and plan a supervised attempt. Use [Learning and Evolution](../../docs/architecture/evolution/) to interpret retrospective feedback and capability proposals. Check [Feature Availability and Limits](../../docs/reference/implementation-status/) before enabling optional services, and [Lifecycle and Trust](../../docs/extending/lifecycle/) before changing an installed capability.
