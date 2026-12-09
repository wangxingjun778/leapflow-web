---
title: Validation and Change Management
weight: 3
---

A configuration change, an installed plugin, and a successful task provide different kinds of evidence. Use a staged validation workflow to identify what changed, confirm that the intended capability is available, and observe its behavior under a bounded task.

## Before changing an installation

- Define the intended outcome and the affected profile, workspace, service, or workcell.
- Record effective settings and the installed version.
- Identify active clients, pending approvals, and device leases that a restart could interrupt.
- Preserve the configuration needed to return to the previous state. Keep credentials and private evidence out of shared reports.

```bash
leap doctor
leap config sources
leap daemon status
```

For a hardware workflow, also inspect `leap hw list` and the relevant node's read-only status.

## Validate in stages

| Stage | Check | Supported conclusion |
|---|---|---|
| Configuration | Fields, scopes, dependencies, and declarations are valid | The setup is structurally consistent |
| Discovery | The expected tools, plugins, models, or devices appear | The installation exposes the required interface |
| Read-only check | A bounded query returns suitable data | The tested observation or API path responds |
| Supervised task | Execute within a reviewed scope and verify postconditions | The task succeeded under the observed conditions |
| Repeated evaluation | Repeat with predefined criteria and changed conditions | Evidence about reliability and transfer within the tested domain |

A model endpoint check establishes only the tested API and output format. Hardware execution additionally requires device commissioning, applicable calibration, consent, and permits.

## Apply and inspect a change

Use the documented configuration or lifecycle command. Read the result to distinguish a saved setting from an active runtime update. Restart only when required, after coordinating affected users and ensuring physical equipment is idle.

After the change:

1. Re-run the relevant discovery and read-only checks.
2. Confirm the expected version, enabled state, and effective configuration.
3. Run the smallest supervised task that exercises the changed boundary.
4. Inspect output, intervention history, and observed side effects.
5. Retain unresolved results explicitly; avoid repeated actions whose earlier effects are unknown.

## Report results

Include the task definition, environment, installed version, input scope, success criteria, observed outcome, and limitations. Distinguish interface conformance, declared suitability, and observed effects. Report refusals, incomplete runs, and interventions alongside successful runs.

For comparative studies, keep the base model and initial conditions controlled, define the evaluation protocol before execution, and report variation across trials. A single successful example supports a case observation; general reliability needs repeated evidence.

## Recovery and rollback

If the change fails, stop further mutations, inspect the known effects, and restore the previous configuration through the normal governed path. Physical recovery requires current observations; a software rollback cannot establish that equipment returned to a safe state.

Continue with [Approval and Recovery](../../architecture/safety/), [Troubleshooting](../../guide/troubleshooting/), or [Hardware Deployment](../../hardware/deployment/) for the relevant boundary.
