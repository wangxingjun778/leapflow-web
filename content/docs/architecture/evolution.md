---
title: Learning and Evolution
weight: 6
---

Learn & Evolve connects practice to reusable procedures, retained knowledge, and governed capability changes. Three workflows address different questions: what a demonstration supports, what an attempted execution teaches, and whether a validated need requires a change.

{{< diagram name="learn-evolve" wide="true" alt="Three independent workflows: demonstration evidence becomes a draft; execution evidence becomes reviewed knowledge; unmet requirements become governed changes with effect verification." caption="Three learning and adaptation workflows. Each has its own trigger and review boundary; an import can complete without changing a capability." >}}

## Choose a workflow

| Workflow | Input | Output | Start here |
|---|---|---|---|
| Demonstration learning | Scoped live recording or existing media | Evidence-linked draft, clarification, or reviewed contribution | [Teaching and Reusing Skills](../../guide/skills/) |
| Execution feedback | Retained evidence from a named session | Retrospective judgments, knowledge, and revision proposals | Finalize session evidence below |
| Capability evolution | A validated, task-relevant unmet need | Reuse, escalation, or a governed change with effect verification | Review the live catalog and enable the proposal path explicitly |

## Learn from demonstrations

`learn_from_media`, `/teach import`, and `leap teach --from-video` use the same finite learning workflow. Source access, media inspection, and model disclosure remain bound to the caller's scope. Importing existing media starts no live recorder or actuator action.

| Stage | Purpose | Boundary |
|---|---|---|
| Admit evidence | Identify the source, inspected intervals, and retained media | A reference alone grants no access |
| Understand and assess | Recover intent, roles, transitions, reusable lessons, coverage, and contribution | Missing observations remain unknown |
| Align capabilities | Relate the procedure to declared operations and workcell topology | Correspondence is advisory; it does not execute hardware |
| Save a reviewable result | Validate the skill document and structured task together | New skills begin at `DRAFT`; existing documents receive revision proposals |

The configured primary multimodal model supplies visual understanding and optional alignment. Input preparation follows its declared capabilities; image-input models receive bounded frames. Privacy consent, service eligibility, and finite analysis budgets still apply.

### Interpret the result

- **Retained evidence:** publication needs more coverage, clarification, or an eligible service.
- **Alignment advice:** resolve current conditions and missing requirements before use.
- **New draft:** review `SKILL.md`, `task.json`, evidence, and uncertainty before supervised execution.
- **Revision proposal:** review the proposed contribution against the selected document version.
- **Reinforcement or no-op:** retain corroboration without duplicating a skill or changing trust.

Historical observations describe the demonstration. Declarations describe available operations. Fresh observations describe the current scene. A historical endpoint cannot satisfy a current execution postcondition, and visual evidence cannot establish unseen force or calibrated geometry.

## Evaluate an attempted execution

Execution feedback retains action starts, completions, failures, and available environment observations. Finalization seals the new evidence window for an explicitly named session and queues durable evaluation. Workspace, session identity, and the evaluated window remain associated.

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

The teacher evaluates the retained attempt with hindsight and can produce step judgments, improvement advice, knowledge, and document revision proposals. Judgments distinguish `optimal`, `acceptable`, `suboptimal`, and `harmful`. They require interpretation in light of what the acting agent could observe at the time.

Evaluation depends on retained evidence and eligible services. It does not automatically train model parameters or establish task improvement. Disabling `evolution.enabled` prevents structural changes while leaving evaluation and knowledge retention as separate responsibilities.

### Physical recording and datasets

The node skill `episode.record` records operator-driven demonstrations without issuing actuator commands. It still holds the workcell lease and requires consent for each run. Completed runs can be labeled through `hw_skill_label`.

Raw demonstration exports and summarized attempt records serve different purposes and have separate retention lifecycles. Export supports an independent offline training pipeline, with format availability depending on installed dependencies. Dataset export is not a prerequisite for retrospective evaluation of retained session events.

## Govern a capability change

A failed tool call, changed environment, or teacher suggestion supplies candidate evidence. Establish task relevance, express the requirement, and resolve it against the live catalog before proposing an acquisition.

| Outcome | Meaning | Consequence |
|---|---|---|
| Absorb | Existing mechanisms cover the change | Retain knowledge without changing the catalog |
| Rebind | An installed capability meets the need | Reuse the available capability |
| Acquire | The requirement remains unmet | Propose a candidate through validation and approval |
| Escalate | Human choice, credentials, scope, or policy action is needed | Request intervention |

Structural evolution is disabled by default:

```bash
leap config set evolution.enabled true
```

Enabling it permits the governed proposal workflow. It grants no execution exemption. Generated capabilities begin at `DRAFT`, and applicable policy, approval, sandboxing, and lifecycle controls continue to apply.

### Verify and retain the outcome

A change record links evidence, requirements, resolution, decisions, actual changes, and observed effects. The proposed improvement and the observed result remain separate. No-op, refusal, failure, unresolved verification, isolation, and retirement are meaningful outcomes.

Report validation at the level established:

| Level | Supported conclusion |
|---|---|
| Interface conformance | The artifact or capability meets its declared contract |
| Declared suitability | Available operations match the requirement |
| Observed effect | Current outcome evidence supports the expected effect |

Repeated trials and independent checks are needed for broader claims about reliability or improvement. Resolve unused or rejected proposals explicitly, or retain them with a reason.

## Trust and consent remain scoped

Plugin trust follows `DRAFT → CANDIDATE → VERIFIED → PRODUCTION` through consecutive successes, with demotion after consecutive failures. A software defect freezes the affected plugin until an explicit reset returns it to `DRAFT`.

Plugin trust, skill maturity, hardware-channel trust, and operational instance state have different purposes. None substitutes for current physical conditions or an operation's consent requirements. Plugin management mutations follow high-risk approval policy; eligible `PRODUCTION` reloads have a specific exemption.

See [Lifecycle and Trust](../../extending/lifecycle/) for lifecycle details and the [Learn & Evolve report](../../../blog/learn-evolve/) for methodology, evaluation design, and limitations. The [World Models and Harness Evolution reference](../harness-evolution/) develops resolution-before-acquisition, the plugin/Harness boundary, the LeapSpace–LeapFlow–LeapBoard causal plane, and evaluation non-claims in detail.
