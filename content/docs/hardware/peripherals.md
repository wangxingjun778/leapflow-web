---
title: Peripheral Previews and Controls
weight: 9
---

LeapBoard derives peripheral panels from channel declarations. Adding a compatible peripheral needs a provider and transport, not a device-specific board view. See [Hardware and Skill Extensions](../../extending/hardware/) for implementation and [Readiness](../readiness/) for write preconditions. The [Peripheral Integration Reference](../peripheral-reference/) supplies the complete five-step contract, consent-routing details, preview ownership, configuration, and host–node operation procedures.

## Declaration-driven presentation

| Declared fact | Presentation |
|---|---|
| `representation: scalar`, positive sample rate | Value, trend, sparkline, declared envelope band |
| `representation: state` | State value |
| `representation: frame` | Binary preview panel |
| Writable direction | Control derived from its envelope |
| `privacy: environment` or `personal` | Consent notice and gated read |

`device_class` is a free-form grouping label, not authority to decide permitted operations. `allowed_values` yields a select; declared min/max and quantization yield a stepped slider; otherwise a control uses a plain field. Media `sample_rate_hz` is a capture ceiling, not a scalar sampling cadence. Frames do not enter scalar reading segments or DuckDB aggregate windows.

## Inspect from the TUI

```text
/board hardware
/board devices
/board device DEVICE_ID
/board preview DEVICE_ID [CHANNEL]
/board rescan
```

Hardware is one lens: the fleet or a selected device. IDs accept a unique prefix; an ambiguous prefix reports candidates. Default discovery/rescan enumerates metadata without opening cameras. Discovery is not permission for an emitting or remote scanner. Opening a page does not autostart capture.

## Read consent

| Privacy | Meaning | Policy |
|---|---|---|
| `none` | Does not disclose surroundings | No privacy-specific read grant |
| `environment` | Room camera or microphone | Medium-risk read consent |
| `personal` | Screen or personal location | High-risk read consent |

Privacy-gated reads refuse before transport acquisition when the gate is missing, broken, or denied. A platform permission dialog cannot substitute for the runtime's consent. Capture has no permanent read grant; a session grant avoids per-frame prompts within its scope.

The board can display a daemon-raised prompt for its own preview request, or `/board preview` can display it in the TUI. Both use the same approval authority. The browser renders only policy-supplied choices and submits the human answer through `approval.resolve`; it cannot invent an always-allow option or grant itself capture. The originating request waits for its answer and unresolved prompts are denied on teardown.

A local environment camera's session family can cover its probe, stream, and another local camera observing the same space. Microphones remain a separate family; personal, remote, and unknown devices remain per-device. Audits still name the actual device/channel. **Allow once** returns one still or level sample; it never becomes continuous capture. Screens are not enumerated by default (`hardware.media_screens: false`). Microphones expose level only, not retained audio or playback.

## Shared, bounded previews

The preview broker captures once per channel for multiple viewers, serializes access under the registry's device I/O lock, and gives each viewer its own named lease. Closing a panel explicitly releases that lease; the last viewer releases the source. The idle timeout is a lost-client fallback, default 5 s. A one-shot frame read holds no continuous-preview lease.

| Profile | Requested width | FPS | JPEG quality |
|---|---|---|---|
| Economy | 640 px | 4 | 60 |
| Balanced (default) | 960 px | 8 | 75 |
| Detail | 1280 px | 30 | 85 |

Declarations and profile ceilings clamp every request. Profile identity is included in cached-frame selection. The selector is a browser-local request preference, not a durable settings editor. Live `active`, `viewers`, and `frame_age_ms` describe actual capture; a bound/connected transport alone does not.

Frames use discrete binary WebSocket messages with latest-only decoding/drawing, not a growing MJPEG backlog. The initial still/sample surfaces typed refusal text before streaming. Scalar level displays use a browser-local bounded waveform, not an audio-history store.

| Board endpoint | Purpose |
|---|---|
| `GET /api/media/ws` | Latest-only binary JPEG preview |
| `GET /api/media/frame` | One still and textual refusal |
| `GET /api/media/level` | Privacy-gated scalar level |
| `POST /api/media/release` | Release the caller's viewer lease |

The matching daemon methods include `hardware.preview.stream`, `hardware.preview.release`, and `hardware.preview.status`. These interfaces still require the board's normal access and caller scope.

## Controls request the ordinary write path

**Preview change** calls `hardware.write_request` with `dry_run: true`; **Request approval** uses `dry_run: false`. Both delegate to ordinary `hw_configure`, `hw_actuate`, or `hw_dispense` handlers, selected from the channel's declared effect rather than a browser-supplied tool name.

The handler owns feasibility, action descriptor, approval, audit, and side-effect outcome. A browser request is not consent and creates no alternate write path. Preview can perform reads/probes but no actuator write. Restore reported readiness gaps before asking for a real action. See [Readiness](../readiness/).

## Configuration and host metrics

| Setting | Default / behavior |
|---|---|
| `hardware.enabled` | Passive hardware discovery enabled |
| `hardware.providers` | `yaml,host,media`; emitting/remote scanners are opt-in |
| `hardware.host_interval_s` | 5 s baseline, slower for some host channels |
| `hardware.host_include`, `hardware.host_exclude` | Channel-ID prefix filters |
| `hardware.media_screens` | False |
| `hardware.media_microphones` | True; level only |
| `hardware.media_exclude_usb` | Linux USB VID or VID:PID exclusions for dedicated camera owners |
| `hardware.preview_max_fps` | 30 |
| `hardware.preview_max_width` | 1280 px |
| `hardware.preview_quality` | 85 |
| `hardware.preview_idle_timeout_s` | 5 s |
| `hardware.rediscover_interval_s` | 0, automatic rediscovery off |

Hardware provider/preview settings require the owning runtime's restart. Account for [node shutdown consequences](../deployment/#stopping-is-not-power-off-or-parking) before restarting physical services.

The host provider exposes one read-only `host` device with namespaced CPU, memory, disk, network, battery, and thermal channels as available. Optional `psutil` expands coverage; missing sensors remain absent, never fabricated zeros. Host writes are refused without side effects. Discovered interface/filesystem filtering and channel limits keep inventory bounded; inspect reported omissions instead of treating this as a full monitoring inventory.

## Shared vision and freshness

`FrameHub` retains the latest framesets from a `FrameProducer` (`grab(timeout_s)`, `capabilities()`), with one pump per open source. Multiple consumers share acquisition; derived views use bounded workers outside lifecycle locks. Device holds own lifetime, and disconnect releases only that connection's holds.

`after_monotonic` is source-process-local. Across LHP, use `max_age_ms` evaluated on the node's clock and `min_sequence`; impossible bounds return `frame_timeout`. `capture_rgbd` retains aligned raw depth, intrinsics, and calibration and normally waits for a post-call frameset. Receipt timestamps are not proof of simultaneous exposure. `CaptureGroup` captures members concurrently and reports skew; it cannot create hardware synchronization.

Health tracks stale delivery, recovery, and sample loss as typed metadata signals. Image bytes do not enter scalar history or ordinary LLM context. See [Cameras and Perception](../vision/) for evidence ownership and retention.

### Optional display encoders

RealSense can select `preview_encoder: opencv` and `preview_depth: native` with the vision extra. These affect JPEG display only, never metric task RGB-D. Native depth has its own geometry (`aligned_to_color: false`) and cannot be overlaid on color for measurement. Histogram depth colors show relative rank, not metric range. Missing selected encoders return `preview_encoder_unavailable` before SDK capture; Pillow is the portable choice.

Thread-safe `PlaneEncoder.encode(plane, *, max_width, quality)` implementations register factories in `leapflow.hardware.vision_encoders`. Built-in names take precedence. The input buffer is borrowed only during that synchronous call; returned JPEG bytes are owned.

### ROS 2 ownership

With LeapFlow owning the camera, an explicit LHP sidecar publishes bounded `sensor_msgs/CompressedImage` previews without opening it again:

```bash
source /opt/ros/YOUR_DISTRO/setup.bash
export ROS_LOCALHOST_ONLY=1
python -m leapflow.hardware.vision.ros_bridge \
  --endpoint tcp://127.0.0.1:8767 --device camera_front \
  --channel camera.color.preview --token-file /path/to/private-token \
  --max-width 640 --quality 70 --fps 8
```

Use an interpreter with both LeapFlow dependencies and the ROS distribution's `rclpy`/`sensor_msgs`. There is no pip `rclpy` extra. The default topic is `/leapflow/DEVICE/CHANNEL/PATH/compressed`; disconnect releases the sidecar's holds. Subscribers cannot individually be consent-gated by LeapFlow, so protect DDS/SROS2 egress at deployment level. This bridge is not raw metric depth or `CameraInfo` delivery.

With a ROS driver owning the camera, keep LeapFlow's SDK opener closed and consume image topics through `ROS2Transport`/`RosImageProducer`. This ingress supports previews, not calibrated `capture_rgbd` for robot skills. Never run both owners. Middleware/OS migrations, hardware triggers, shared-memory transport, and GPU codecs are separate work.
