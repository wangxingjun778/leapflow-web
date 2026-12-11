---
title: 'Trust is earned: reliability within a governed scope'
summary: 'How plugin reliability, operational state, and action consent remain separate throughout an evidence-driven lifecycle.'
date: '2026-11-19'
authors: [LeapFlow Team]
categories: [Safety]
tags: [trust, plugins, approval, governance]
diagram: leapflow-learn-evolve
cover:
  alt: 'Independent evidence chains for demonstration learning, execution feedback, and capability evolution'
---

A plugin can be installed and enabled before its reliability is established. An agent runtime therefore needs to distinguish capability availability from evidence about its behavior, and both from permission to perform a particular action.

LeapFlow records plugin trust through a progressive lifecycle. This article explains what that record supports, how failure changes it, and why physical execution retains additional consent and readiness requirements.

## A reliability record with four levels

```text
DRAFT → CANDIDATE → VERIFIED → PRODUCTION
```

| Level | Interpretation |
|---|---|
| `DRAFT` | New or unproven capability; governed use and applicable isolation |
| `CANDIDATE` | An initial record of consecutive successes |
| `VERIFIED` | Further consecutive evidence of reliability |
| `PRODUCTION` | Sustained reliability, eligible for specific policy exemptions |

The default promotion thresholds are 5, 20, and 50 consecutive successes. Three consecutive failures cause demotion. A software defect freezes the affected plugin; renewed probation requires an explicit reset to `DRAFT`. A frozen plugin cannot recover trust through success alone.

These levels describe recorded behavior within the plugin lifecycle. They do not establish that every operation will be correct under changed inputs or a different environment.

## Availability, operational state, and trust

A plugin may retain its trust history while disabled. Enabling it restores an operational capability under current policy; it does not create a new approval for every action it can perform.

Separating these states lets an operator pause a capability without discarding useful history. It also allows an unreliable capability to be isolated while retaining the evidence needed to investigate it.

## An exemption has a specific scope

A reload of an eligible `PRODUCTION` plugin can be auto-approved. Lower trust levels require approval. Other management mutations continue to follow their own high-risk policy.

This exemption concerns reload. It does not authorize arbitrary file changes, outbound messages, hardware writes, or a physical skill whose consent policy requires approval on every run. Plugin trust, skill maturity, hardware-channel trust, and instance lifecycle have independent responsibilities.

## Interpreting success

Reliability records need to be interpreted alongside the actual task outcome. A returned response establishes that a call produced output; follow-up observations establish whether the intended effect occurred.

A timeout may leave a side effect uncertain. A teacher may judge a step favorably without an independent measurement of task success. Retaining those distinctions helps prevent a confidence label from becoming unsupported evidence of physical effectiveness.

## From a draft to supervised use

A demonstration can produce a reviewable skill draft. Review its conditions, evidence gaps, and current capability alignment before use. Installing or importing the artifact provides no blanket grant for execution.

For a physical attempt, confirm current observations, calibration, applicable permits, and workcell consent. Record the outcome separately from the draft's quality or the plugin's trust level.

## Using trust as one source of evidence

Progressive trust makes reliability history inspectable. Its value depends on preserving scope, treating failures explicitly, and verifying the outcomes that matter to the task.

See [Lifecycle and Trust](../../docs/extending/lifecycle/) for management behavior, [Skills](../../docs/guide/skills/) for review and supervised reuse, and [Approval and Recovery](../../docs/architecture/safety/) for uncertain effects.
