---
title: Hardware and Skill Extensions
weight: 4
---

A hardware extension declares a device, provides a transport, or implements a skill that uses declared capabilities. Package installation makes an extension discoverable; device configuration, node-local dependencies, qualification, and applicable consent are separate prerequisites.

## Choose the seam

| You are adding… | Implement | Entry-point group |
|---|---|---|
| Device discovery and channel declaration | `HardwareContextProvider` | `leapflow.hardware.providers` |
| How commands reach one device | `HardwareTransport` (`open`, `close`, `read`, `write`, `probe`, `halt`) | `leapflow.hardware.transports` |
| Frames from a device that produces them | `FrameTransport` (optional side protocol) | `leapflow.hardware.transports` |
| A node-local behavior | `NodeSkill` | `leapflow.hardware.skills` |
| Frame persistence | `FrameStore` | explicit registration |

A declared channel becomes a LeapBoard preview or control with no board code. Readiness preconditions are declared on the device, not coded into the skill.

## A NodeSkill is plan → execute

The interface separates `plan(ctx, args) -> SkillPlan` from `execute(ctx, plan) -> SkillOutcome`. The skill specification declares its name, argument schema, and whether it observes or actuates. These signatures describe the contract, not a complete plugin implementation.

Planning observes the scene, validates arguments, and returns an immutable plan without actuator writes. A plan digest binds review to the selected content. Execution runs next to the device, rechecks local safety, and returns an outcome; permit requirements depend on the declared write mode.

Use supplied scene, frame, and motion interfaces. Device connections and vendor SDK access belong to the transport, allowing the same skill to operate against different compatible devices.

## Optional planning extensions

| Protocol | Adds |
|---|---|
| `PreparedPlanningSkill` | Prepares immutable jobs for bounded parallel evaluation |
| `PlanningAlternativesSkill.alternatives` | Bounded task-equivalent programs after an infeasible request (`planning.auto_variants` defaults to true) |
| `PlanConfirmationSkill.confirm` | Read-only live checks before the selected plan is sealed |
| `ProvidingSkill.provides_in` | Provisions that depend on the workcell the skill is listed in |

An alternative remains subject to the same applicable consent, write-mode, freshness, and lease requirements as the selected skill.

## Effects, leases, and outcomes

- Declare `EFFECT_ACTUATE` only when the skill writes to actuators. Read-only skills are admitted without motion permits but still run under lease and freshness checks.
- Record outcome labels on episodes with `hw_skill_label`. A successful run means the skill's own guards passed; it does not certify task success.
- Errors are `SkillError` subtypes with a category; the runtime maps them to `FailureEnvelope` and records side-effect state so a failed actuation is verified before any repeat.

## Vendor drivers

Install vendor dependencies on the node that owns the device. Load optional SDKs when opening that device and report missing dependencies as recoverable failures. Validate discovery and read-only channels before any commissioned write; an installed driver is not evidence that the hardware is ready.
