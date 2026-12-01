---
title: Hardware and Skill Extensions
weight: 4
---

Hardware extensions come in three shapes: a device (HCP), a transport to reach it, and a skill that uses it. Each is a Protocol with its own entry-point group, so `pip install` is the whole installation.

## Choose the seam

| You are adding… | Implement | Entry-point group |
|---|---|---|
| Device discovery and channel declaration | `HardwareContextProvider` | `leapflow.hardware.providers` |
| How commands reach one device | `HardwareTransport` (`open`, `close`, `read`, `write`, `probe`, `halt`) | `leapflow.hardware.transports` |
| Frames from a device that produces them | `FrameTransport` (optional side protocol) | `leapflow.hardware.transports` |
| A node-local behaviour | `NodeSkill` | `leapflow.hardware.skills` |
| Frame persistence | `FrameStore` | explicit registration |

A declared channel becomes a LeapBoard preview or control with no board code. Readiness preconditions are declared on the device, not coded into the skill.

## A NodeSkill is plan → execute

```python
class NodeSkill(Protocol):
    spec: SkillSpec                    # name, effect (EFFECT_READ / EFFECT_ACTUATE), args schema
    async def plan(ctx, args) -> SkillPlan
    async def execute(ctx, plan) -> SkillOutcome
```

`plan` is pure: it reads the scene, validates arguments against the spec, and returns an immutable `SkillPlan`. `plan_digest(plan)` binds the user's approval to exactly that plan. `execute` runs next to the device under a run-scoped permit, re-checks local safety, and returns a `SkillOutcome`. Nothing moves during `plan`.

Skills may import only `protocol`, `ports`, `geometry`, and `digest` from LeapFlow. Everything else — scene view, frames, motion, grasps — arrives through the ports in `ports.py` (`WorkcellView`, `FrameView`, `MotionFacade`, `ScenePort`, `VisionPort`, ...). A skill that opens a socket or imports a vendor SDK itself is not a skill; put that in a transport.

## Optional planning extensions

| Protocol | Adds |
|---|---|
| `PreparedPlanningSkill` | Prepares immutable jobs for bounded parallel evaluation |
| `PlanningAlternativesSkill.alternatives` | Bounded task-equivalent programs after an infeasible request (`planning.auto_variants` defaults to true) |
| `PlanConfirmationSkill.confirm` | Read-only live checks before the selected plan is sealed |
| `ProvidingSkill.provides_in` | Provisions that depend on the workcell the skill is listed in |

No alternative executes without the normal approval, permit, freshness, and lease gates.

## Effects, leases, and outcomes

- Declare `EFFECT_ACTUATE` only when the skill writes to actuators. Read-only skills are admitted without motion permits but still run under lease and freshness checks.
- Record outcome labels on episodes with `hw_skill_label`. A successful run means the skill's own guards passed; it does not certify task success.
- Errors are `SkillError` subtypes with a category; the runtime maps them to `FailureEnvelope` and records side-effect state so a failed actuation is verified before any repeat.

## Vendor drivers

Drivers (`drivers/piper`, `drivers/realsense`) load their SDK only when a declared device is opened, so the node that owns the hardware owns the dependency. Keep optional imports inside `open`, and report a missing SDK as a typed, recoverable failure.

{{< source "src/leapflow/hardware/providers/__init__.py" "src/leapflow/hardware/transport.py" "src/leapflow/hardware/skills/__init__.py" "src/leapflow/hardware/skills/ports.py" "src/leapflow/hardware/skills/protocol.py" "src/leapflow/hardware/skills/planning.py" "docs/plugins/third_party_plugin_development.md" >}}
