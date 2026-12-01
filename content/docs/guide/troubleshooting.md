---
title: Troubleshooting
weight: 9
---

Start with read-only evidence. A restart, package upgrade, declaration edit, or physical action is a repair step with its own impact, not an automatic diagnostic.

## Collect a bounded snapshot

```bash
leap doctor
leap config sources
leap daemon status
leap host doctor
```

Inside the affected session, inspect `/status`, `/usage`, `/tool`, and `/gateway` as relevant. Redact tokens, access URLs, user content, and private hardware identifiers before sharing logs.

## Common symptoms

| Symptom | Inspect first | Next step |
|---|---|---|
| API key missing | `leap config llm show`, active profile | Store a key through `leap config llm key` |
| Wrong model or context budget | Effective config and endpoint capabilities | Configure the actual served model and supported limit |
| CuaDriver not found / inaccessible | `leap host doctor`, OS permissions | Complete native desktop setup, or use mock host for non-desktop work |
| MCP server unavailable | MCP fields, server lifecycle/authentication | Repair that integration; a host-driver check is not a universal MCP test |
| Setting did not take effect | `config sources`, scope and reload metadata | Remove conflicting override or perform the required authorized reload |
| Empty board / frozen context figures | Client session identity and runtime version | Check engine binding; report cross-session behavior as a defect |
| Device visible but not writable | Verification digest, halt support, declared interlocks | Complete device verification; do not weaken admission |
| `permit_required` | Issuer public key and node startup log | Configure the correct issuer; do not downgrade write mode |
| Camera busy | Current stream/preview owner | Release only the intended owner's capture through its lifecycle |
| Stale object or calibration | Frame age, mount/TCP/intrinsics versions | Re-observe or recalibrate the affected dependency |
| Motion timed out | Current device state and side-effect verdict | Verify before repeating; timeout does not mean no movement |
| Internal defect | Full traceback and audit record | Fix/report the local defect; do not rotate provider credentials |

## Stop semantics

- `/cancel` cancels a turn; it is not a verified physical stop.
- `leap hw estop DEVICE_ID` invokes the declared halt path without ordinary approval delay. Read `stop_effect` and `stop_verified`.
- `leap hw stop` stops a **local node runtime**. It does not park the robot, power it off, or verify object retention after disconnect.
- `leap daemon stop` changes the host daemon, not the hardware node or firmware.

After node exit, its remote control, monitoring, and deadman are unavailable. Keep hardware attended and follow physical safety procedures.

## Preserve useful evidence

A good issue includes the source/runtime version, affected entry point, active scope, minimal steps, typed failure category, and a redacted traceback. Distinguish a refused operation from a failed operation and an uncertain side effect from a confirmed no-op.

Do not open a writer-owned DuckDB from an unrelated process merely to inspect it. Prefer supported runtime query/reporting paths; direct database access can fail on locks or distort diagnosis.

{{< source "src/leapflow/cli/doctor" "src/leapflow/engine/recovery" "src/leapflow/hardware/lhp/node_lifecycle.py" >}}
