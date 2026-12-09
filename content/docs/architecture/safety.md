---
title: Approval and Recovery
weight: 5
---

Approval determines whether an action may start. Recovery determines how a task proceeds after a failure. Both depend on the action's scope, risk, and known effects.

## Review an action

| Action | Typical handling |
|---|---|
| Read-only inspection | Executes under the active access policy |
| Sensitive or mutating operation | Assessed against risk and applicable approval requirements |
| Destructive operation outside permitted bounds | Refused |
| Hardware actuation | Governed by device state, operation, consent, and write mode |
| Plugin management change | High-risk approval, with specific policy exemptions where eligible |
| MCP tool | Default `mutating_only` policy assesses tools lacking a read-only declaration |

An approval binds to the named session, resources, parameters, and limits. It does not extend to a revised action or an unrelated task. Emergency stop remains available without waiting for planner approval.

Before accepting, inspect what will change, where it will happen, and how the action can be stopped. See [Workcells](../../hardware/workcells/) for physical plans and permits.

## Recovery begins with the failure and its effects

The runtime classifies the failure, considers eligible recovery strategies, and applies bounded retry or escalation. Provider outages, invalid inputs, unavailable capabilities, and software defects require different responses.

A software defect halts the affected operation and can freeze plugin trust pending an explicit reset. Report it with redacted diagnostics; repeating the same action is not a corrective measure.

## Verify before replay

A failed request can leave an external effect even when its response was lost. The runtime therefore tracks whether an effect is absent, present, or uncertain.

- A failed side-effecting call stops remaining calls in its tool batch.
- Known or uncertain non-idempotent effects block automatic replay.
- Recovery retains a checkpoint and asks for the necessary verification or intervention.
- Declared idempotent mutations may qualify for different handling under the active policy.

For example, an interrupted transfer cannot be safely repeated solely because the tool reported a timeout. Inspect the current state and the earlier attempt's evidence before deciding the next action.

## Bounded recovery

Turn deadlines, category limits, and an overall recovery budget prevent indefinite retries. A halt, cancellation, or refusal reports what happened and the next required step.

On a halted task:

1. Read the failure category and proposed next step.
2. Inspect retained output and any observable side effects.
3. Resolve missing evidence, credentials, configuration, or human choice.
4. Resume only within the original or newly reviewed scope.

## Retain useful diagnostics

Keep the session identifier, installed version, relevant configuration, failure summary, and observed outcome. Redact credentials, private user content, and hardware identifiers before sharing.

See [Troubleshooting](../../guide/troubleshooting/) for service failures and [Validation and Change Management](../../reference/development/) for controlled changes.
