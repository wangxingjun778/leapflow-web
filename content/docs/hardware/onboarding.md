---
title: Device Onboarding
weight: 2
---

Bring a device up through declaration, discovery, admission, and inspection. Device confirmation is recorded separately from the YAML description and is evaluated by the admission boundary. Unverified writable channels are read-only under the default policy.

{{< diagram name="leapflow-device-onboarding" wide="true" alt="Declaration, discovery, admission, reports, and governed use, with independent operator confirmation." caption="Discovery does not connect to devices. Admission is the shared fail-closed decision point; reports retain refusals, read-only downgrades, and remedies." >}}

## Declare and inspect

```bash
leap hw init my_sensor                       # generate an annotated hc.v1 template
leap hw validate my_sensor                   # parse and check without loading
leap hw list                                 # admitted devices
leap hw describe my_sensor                   # full channel reference
leap hw probe my_sensor                      # read-only connectivity check
leap hw read my_sensor CHANNEL               # read one channel
leap hw status my_sensor                     # transport health and recent events
```

Use `leap hw validate --workcells` for offline workcell validation; optional directory arguments select the declaration locations. `--devices DIR` supplies the device directory. Validation checks the declaration without connecting to or moving a device.

## Verification is digest-bound

After reviewing identity, units, limits, and stopping behavior, record operator verification:

```bash
leap hw verify my_sensor --as OPERATOR_NAME
```

Verification is bound to the declaration's digest; editing it invalidates the prior confirmation. Under the default policy, an unverified device remains observable while writable channels are downgraded to read-only.

`hardware.unverified_policy` selects `deny_write` (default), `prompt`, or `allow`.

## Commissioning

```bash
leap hw commission my_sensor
```

Commissioning is a controlled first write to confirm the write path. It is approval-gated and requires a verified device. A successful commission does not certify the physical effect; observe the device.

## Admission rules

| Rule | Behavior |
|---|---|
| Admission before visibility | Unverified or halt-less devices are demoted to read-only |
| Cap | `hardware_max_devices` (default 16) refuses a directory that suddenly lists hundreds of devices |
| Discovery sources | `yaml,host,media` by default. Media enumerates cameras and microphones without opening them. Transmitters (bluetooth) and leavers (mdns) are opt-in |
| Unknown fields | Refused, never ignored |

Discovery collects declarations without opening devices. Inspect the resulting admission report for accepted devices, rejected declarations, read-only downgrades, and recommended corrections.

- **Reject:** unreadable or invalid declarations, duplicate identifiers, unsupported protocol versions, unknown transports, or device-count limits.
- **Read-only downgrade:** missing stopping capability or confirmation, writable channels without operating limits, or an image channel declared writable.
- **Warning / conditional refusal:** unresolved interlocks and privacy requirements; the associated write or read must satisfy its own policy.

Connections open when an admitted device is used, not merely when it is discovered. After changing a declaration, confirm that the running service has adopted it. Discovery and operator verification do not prove the effect of a later physical action.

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

`estop` requires no approval and invokes the owning node's halt path. Where supported, that path attempts a controlled hold without releasing torque. Read `stop_effect` and `stop_verified`: requesting a halt is not the same as confirming it from feedback. Retain access to the device's independent emergency intervention mechanism.
