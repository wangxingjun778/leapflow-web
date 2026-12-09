---
title: Cameras and Perception
weight: 5
---

Cameras are governed binary channels. A frame is sensitive evidence with an owner, a freshness bound, and a consent scope.

## Declaration

A camera is declared like any device. Its frame channels are binary; the transport advertises the encodings it can produce. RealSense transport is node-local and loads its SDK only when the device is opened.

## Frame ownership

- The node that physically holds the camera captures frames. Remote capture does not run on the host.
- `FrameHub` shares bounded frames and uses available capture synchronization (`vision.sync_tolerance_ms`, `sync_attempts`). Strict synchronization depends on the declared camera capability; it is not guaranteed across arbitrary devices.
- Cross-node frame sharing requires both the workcell `share_frames` switch and the host `hardware.share_frames` switch.
- `hw_read` on a frame channel returns metadata; image bytes stay in the caller's short-term cache.

## Perception skills

| Skill | Behavior |
|---|---|
| `perceive.locate` | Returns object ids and base-frame geometry in mm for text queries; needs a configured detector (`models.locator`) |
| `perceive.snapshot` | Passive frame capture; ordinary snapshots are volatile |

Object ids expire. Re-observe before acting on a stale id. `perceive.locate` does not move anything.

## Evidence export

For specialist-only analysis, request a fresh snapshot with export:

> Run `perceive.snapshot` through `hw_skill_run` with `export_evidence: true`.

Export requires `share_frames`, `hardware.share_frames`, and separate transient-retention consent. The result exposes opaque session artifact ids, not an image attached to the chat model. Call `model_query` directly with those ids.

`hardware.snapshot_evidence` bounds retention: at most 300 s (also capped by native validity), 64 MiB per session, 1 MiB per JPEG/PNG/WebP frame. Artifacts are private, sensitive, non-syncable, checksum-bound, and inaccessible from another workspace or session. A full quota refuses new artifacts without eviction. Expiry, runtime restart, and canceled writes cannot renew artifact authority.

## LeapBoard preview

```text
/board devices
/board preview DEVICE_ID [CHANNEL]
```

Listing does not open a camera. Preview establishes the consent a browser cannot obtain for itself, then delivers frames under a bounded lease. A blank preview can mean a busy device, an expired lease, disabled sharing, or no supported binary channel — read the reported reason.

## Consent and locality

Localhost does not prove local processing; a proxy may relay to a cloud service. Unknown locality refuses sensitive media. Native VLA or world-action use requires the real processor and output decoder on the serving side plus separately approved deployment, native, and embodiment evidence. A client codec cannot add an unsupported native head.

## Calibration dependency

Perception results are only as good as the frames they are expressed in. `perceive.locate` resolves transforms from valid calibration records; a `drifted` or `insufficient_accuracy` frame does not resolve. See [Calibration](../calibration/).

{{< source "src/leapflow/hardware/vision/" "src/leapflow/hardware/skills/builtin/scene.py" "src/leapflow/hardware/skills/builtin/frame_lifecycle.py" >}}
