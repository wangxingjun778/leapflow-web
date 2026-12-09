---
title: Device Onboarding
weight: 2
---

Bring a device up through declaration, discovery, admission, and inspection. Device confirmation is recorded separately from the YAML description and is evaluated by the admission boundary. Unverified writable channels are read-only under the default policy.

## Onboarding ladder

```bash
leap hw init my_sensor                       # generate an annotated hc.v1 template
leap hw validate my_sensor                   # parse and check without loading
leap hw list                                 # admitted devices
leap hw describe my_sensor                   # full channel reference
leap hw probe my_sensor                      # read-only connectivity check
leap hw read my_sensor CHANNEL               # read one channel
leap hw status [my_sensor]                   # transport health and recent events
leap hw verify my_sensor --as OPERATOR_NAME  # digest-bound human verification
leap hw permit-key                           # Ed25519 keypair for execution permits
```

`leap hw validate --workcells [DIR]` admits workcell declarations offline. `--devices DIR` supplies the device directory for that check.

## Verification is digest-bound

`leap hw verify` records a `ContextProvenance` entry in `<profile>/hardware/verified.json`, bound to the declaration's digest. Editing the declaration invalidates the verification. An unverified device is observable but not commandable: writable channels are demoted to read-only.

`hardware.unverified_policy` selects `deny_write` (default), `prompt`, or `allow`.

## Commissioning

```bash
leap hw commission my_sensor [CHANNEL]
```

Commissioning is a controlled first write to confirm the write path. It is approval-gated and requires a verified device. A successful commission does not certify the physical effect; observe the device.

## Admission rules

| Rule | Behavior |
|---|---|
| Admission before visibility | Unverified or halt-less devices are demoted to read-only |
| Cap | `hardware_max_devices` (default 16) refuses a directory that suddenly lists hundreds of devices |
| Discovery sources | `yaml,host,media` by default. Media enumerates cameras and microphones without opening them. Transmitters (bluetooth) and leavers (mdns) are opt-in |
| Unknown fields | Refused, never ignored |

`HardwareRegistry.load()` collects declarations from context providers without opening devices. Its admission boundary returns `AdmissionNote` records; `LoadReport` separates admitted and rejected devices and provides the reason and remedy.

- **Reject:** unreadable or invalid declarations, duplicate identifiers, unsupported protocol versions, unknown transports, or device-count limits.
- **Read-only downgrade:** missing stopping capability or confirmation, writable channels without operating limits, or an image channel declared writable.
- **Warning / conditional refusal:** unresolved interlocks and privacy requirements; the associated write or read must satisfy its own policy.

`declaration_digest` excludes node-private transport configuration so host and node can compare the same public declaration. The registry lazily opens admitted transports, and `reconcile()` makes declaration changes visible without a restart. Discovery and verification do not prove the physical effect of a later action.

## Read-only inspection

```bash
leap hw pause my_sensor      # pause daemon sampling
leap hw resume my_sensor     # resume daemon sampling
leap hw replay SEGMENT.ndjson
```

`pause` affects sampling, not the device. `replay` runs a raw NDJSON segment through the event detector for diagnosis.

## Emergency stop

```bash
leap hw estop my_sensor
```

`estop` requires no approval and runs node-local. It invokes the declared halt path, holds actuators in place under power, and reports `stop_effect` and `stop_verified`. Read both: a halt that was requested is not the same as a halt that was confirmed by feedback.

{{< source "src/leapflow/cli/commands/hardware.py" "src/leapflow/hardware/registry.py" "src/leapflow/hardware/context.py" >}}
