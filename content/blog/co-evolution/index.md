---
title: 'Environment changes and accountable adaptation'
summary: 'A method for connecting observed changes to task requirements, live capability resolution, governed proposals, and verified effects.'
date: '2026-11-05'
authors: [LeapFlow Team]
categories: [Research]
tags: [evolution, capability, governance]
diagram: leapflow-learn-evolve
cover:
  alt: 'Capability evolution from evidence through requirements, resolution, governance, and verification'
---

An agent's environment changes over time. Services become unavailable, dependencies differ, and devices are replaced. Useful adaptation requires an explanation of how a change affects the current task, which capability is needed, and whether a proposed intervention improves the outcome.

LeapFlow connects these questions through observed evidence, live catalog resolution, and governed capability changes. Structural evolution is opt-in. This article develops the method through a simple availability example and identifies the evidence needed to evaluate it.

## Establish task relevance

Suppose a task needs a particular observation and its original service becomes unavailable. The observed outage identifies a change. The task requirement determines whether that change prevents progress.

A host fingerprint or changed configuration hash can help locate a difference, but neither establishes its effect on the task. Record the affected operation, relevant constraints, and available evidence before choosing an adaptation.

## Resolve the requirement against current capabilities

The next step is live catalog resolution. Another installed capability may already satisfy the requirement.

| Result | Adaptation |
|---|---|
| Current mechanisms still cover the task | Retain the observation without changing the catalog |
| Another installed capability meets the constraints | Rebind the task to that capability |
| The requirement remains unmet | Propose an acquisition through governance |
| Credentials, scope, or human choice are missing | Escalate for intervention |

Reuse avoids unnecessary additions and gives a concrete explanation for leaving the installation unchanged. A recorded no-op is therefore an informative result.

## Review the proposed change

An acquisition proposal states the expected contribution and the evidence motivating it. Policy, validation, approval, and lifecycle controls govern the actual change. Generated capabilities begin at `DRAFT`; enabling evolution does not waive execution consent.

For the unavailable-observation example, a replacement must meet the task's data, freshness, and privacy requirements. Successful installation establishes availability of a candidate interface. Subsequent use must test whether the observation supports the intended task.

## Preserve a causal account

The change record associates:

1. Observed evidence and the task requirement.
2. Live resolution and the selected response.
3. Policy, approval, and validation decisions.
4. Actual changes and their versions.
5. Expected and observed effects.
6. Retention, isolation, rollback, or retirement decisions.

Refusal, failed validation, no-op, and unresolved verification remain explicit outcomes. They explain both changes and decisions to stay unchanged.

## Evaluate the effect

Separate interface conformance, declared suitability, and observed effectiveness. Define a success criterion before the change and compare subsequent attempts under controlled conditions. Include failures, interventions, latency, and side effects in the report.

A replacement can improve one task while weakening another. Repeat the evaluation across relevant conditions before drawing a broader conclusion about transfer or reliability. Resolve unused proposals and artifacts explicitly rather than allowing them to accumulate without a stated purpose.

## Adaptation as a testable hypothesis

An accountable adaptation links an environmental observation to a justified intervention and a checked outcome. The causal record makes that relationship inspectable; empirical evaluation establishes whether the intervention helped.

See [Learning and Evolution](../../docs/architecture/evolution/) for the workflow and [Validation and Change Management](../../docs/reference/development/) for a staged evaluation sequence.
