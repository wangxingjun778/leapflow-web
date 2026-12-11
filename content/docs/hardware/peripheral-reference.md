---
title: Peripheral Integration Reference
weight: 11
description: Provider and transport contracts, declaration-driven panels, consent, shared previews, and capture ownership.
---

LeapBoard derives peripheral views from channel declarations. Device classes group presentation; they do not decide authority or available operations. Start with [Peripheral Previews and Controls](../peripherals/) for operator commands.

## Integration contract

| Step | Contract |
|---|---|
| Discover | `HardwareContextProvider.discover()` enumerates metadata without device acquisition or slow subprocess work |
| Transport | Implement `open`, `close`, `read`, `write`, `probe`, and `halt` |
| Media capability | Implement the optional runtime-checkable `FrameTransport` for frame channels |
| Register | Scoped plugin registration or external provider/transport entry points |
| Declare and admit | Channel representation, privacy, effects, limits, and lifecycle conditions determine eligibility |

```python
async def read_frame(
    self, channel_id: str, *, max_width: int = 0, quality: int = 0
) -> FrameReading: ...
```

Frame support is a side protocol, not a seventh hardware method. A missing capability returns `transport_not_frame_capable`. `FrameReading` is not a scalar `Reading`: images do not have aggregate means and must not enter scalar NDJSON segments or DuckDB windows.

External factories register in `leapflow.hardware.providers` and `leapflow.hardware.transports`. Built-in names take precedence. Plugin registrations belong to the plugin's lifetime scope so reload cannot leave stale factories.

## Declaration-driven panels

| Channel fact | Presentation |
|---|---|
| Scalar with positive sample rate | Value, trend and declared envelope band |
| State | State value |
| Frame | Binary preview |
| Writable direction | Envelope-derived control |
| `privacy: environment` or `personal` | Gated observation and consent notice |

`allowed_values` produces a select; min/max and quantization produce a stepped slider; otherwise a plain field is used. Media `sample_rate_hz` is a capture ceiling, not a scalar sampling schedule. Discovery and page loading do not start capture.

## Read consent

`none` adds no privacy-specific grant. `environment` and `personal` require the corresponding observation consent. Refusal occurs before acquiring the transport when approval is unavailable, broken, or denied. OS permissions do not substitute for runtime consent.

The TUI and the originating board preview may carry the same daemon-raised question. The browser renders policy-supplied choices and returns the human decision through `approval.resolve`; it cannot authorize unrelated requests or invent permanent capture. The originating request waits, and unresolved prompts are denied at teardown.

An applicable session family can cover local environment cameras observing the same space. Microphones are a separate family; personal, remote, and unknown devices remain per-device. Audits still identify each actual device/channel. Allow-once returns one still or level sample, not continuous capture. Screens are disabled in default discovery; microphones expose levels, not retained audio or playback.

## Shared previews

One upstream capture serves multiple viewers under the registry's device I/O lock. Each viewer owns a named lease; closing it releases only that viewer. The last viewer releases acquisition. The configured idle timeout handles lost clients, not normal cleanup. One-shot reads do not own continuous preview leases.

| Profile | Width | FPS | JPEG quality |
|---|---|---|---|
| Economy | 640 px | 4 | 60 |
| Balanced | 960 px | 8 | 75 |
| Detail | 1280 px | 30 | 85 |

Declarations and configured ceilings clamp requests. Profile identity participates in cached-frame selection. The selector is a browser-local preference, not durable configuration. `active`, `viewers`, and `frame_age_ms` report actual capture rather than inferred connection state.

| Endpoint | Contract |
|---|---|
| `GET /api/media/ws` | Discrete binary JPEG messages, latest-only decoding and drawing |
| `GET /api/media/frame` | One still, including textual refusal |
| `GET /api/media/level` | Gated scalar observation, bounded browser-local waveform |
| `POST /api/media/release` | Release the caller's lease |

Daemon counterparts include `hardware.preview.stream`, `hardware.preview.release`, and `hardware.preview.status`. Normal board access and caller scope still apply.

## Writes use the ordinary handler

`hardware.write_request` with `dry_run: true` previews feasibility without actuator writes; reads/probes may occur. With `dry_run: false`, the declared effect selects `hw_configure`, `hw_actuate`, or `hw_dispense`. The browser cannot select a gentler tool classification.

The ordinary handler owns feasibility, action descriptors, consent, audit, and side-effect outcomes. A board request creates no second write path. Restore [readiness](../readiness/) gaps before requesting an action.

## Configuration and host metrics

Provider defaults are `yaml,host,media`. Emitting or remote discovery is opt-in. `hardware.host_include`/`host_exclude` filter channel prefixes; `media_screens` defaults false and `media_microphones` exposes levels only. `preview_max_fps`, `preview_max_width`, `preview_quality`, and `preview_idle_timeout_s` bound capture. `rediscover_interval_s: 0` disables automatic rescans. These settings require the owning runtime's restart.

The host provider exposes one read-only device with available CPU, memory, disk, network, battery, and thermal channels. Optional `psutil` expands coverage. Missing sensors remain absent rather than zero. Inventory filters and channel bounds can omit entries; this is not a complete monitoring inventory.

## Shared vision and freshness

`FrameProducer` exposes `grab(timeout_s)` and `capabilities()`. `FrameHub` keeps the latest frameset with one pump per open source; derived views run in bounded workers outside lifecycle locks. Device holds own lifetime, and disconnect releases only the connection's holds.

`after_monotonic` is source-process-local. Across LHP, use node-evaluated `max_age_ms` and `min_sequence`; impossible bounds return `frame_timeout`. `capture_rgbd` preserves aligned raw depth, intrinsics, and calibration, normally awaiting a post-call frameset. Receipt time does not prove simultaneous exposure. `CaptureGroup` captures concurrently and reports skew without manufacturing hardware synchronization.

Stale delivery, recovery, and sample loss enter the typed signal pipeline as health metadata, not image bytes in scalar history or ordinary model context.

## Encoders and ROS ownership

Optional `preview_encoder: opencv` and `preview_depth: native` affect JPEG display only, not metric task RGB-D. Native depth is not color-aligned; histogram colors indicate relative rank rather than distance. Missing selected encoders return `preview_encoder_unavailable`. Thread-safe `PlaneEncoder.encode(plane, *, max_width, quality)` factories register in `leapflow.hardware.vision_encoders`; input is borrowed during the call and output bytes are owned.

With LeapFlow owning the camera, an explicit LHP ROS sidecar publishes bounded `sensor_msgs/CompressedImage` without opening it again. Use an interpreter containing LeapFlow and the ROS distribution's `rclpy`/`sensor_msgs`. Protect DDS/SROS2 egress because subscribers are not individually consent-gated by LeapFlow. This is not raw metric depth or `CameraInfo` delivery.

With a ROS driver owning the camera, keep the LeapFlow SDK opener closed and consume topics through `ROS2Transport`/`RosImageProducer`. This ingress supports previews, not calibrated `capture_rgbd` for robot skills. Never run both owners. Hardware triggers, GPU codecs, shared-memory transport, and OS/middleware migrations are separate work.

## Node operations

See [Host and Node Deployment](../deployment/) for connection setup and profile-scoped `leap hw stop`. Normal shutdown cancels runs/leases, attempts halts, and releases sources; it does not certify physical stopping, parking, power-off, or object retention after disconnect. Node monitoring and remote control become unavailable. Keep hardware attended with an independent intervention path.
