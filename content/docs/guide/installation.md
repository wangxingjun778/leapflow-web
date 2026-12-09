---
title: Installation
weight: 1
---

Install the base runtime first, then add only the dependencies needed by the selected workflow. Software installation, platform permissions, and hardware qualification are separate steps.

## Base runtime

```bash
python -m pip install leapflow
leap --help
```

The distribution requires Python 3.10+. The base installation includes the OpenAI-compatible client, MCP client support, DuckDB, the TUI, and the `aiohttp` LeapBoard server. Optional package availability does not imply desktop or hardware readiness.

## Optional dependencies

| Extra | Purpose | Boundary |
|---|---|---|
| `anthropic` | Native Anthropic Messages API | Different wire format from OpenAI compatibility |
| `web` | Improved main-content extraction | Basic web fetching already exists |
| `hub` | ModelScope skill hub integration | Optional external service |
| `huggingface` | Hugging Face hub integration | Optional external service |
| `vision` | NumPy and OpenCV `<5` | Camera processing/preview encoding; not a vendor SDK |
| `leapcalib` | Numerical calibration methods | Compute discovery grants no acquisition or activation authority |
| `robot` | Torch, serial, image and policy dependencies | Install where the policy/device workflow needs them |
| `benchmark` | Gymnasium and dataset dependencies | Standalone qualification harness |
| `leapspace` | PyQt6 and optional CUA sandbox | Sandbox dependency supports Python 3.11–3.13 |
| `dev` | Pytest, Ruff, xdist, coverage | Development only |

```bash
python -m pip install 'leapflow[anthropic,web]'
```

The package exposes `leap`, `leap-bench`, and `leap-calib`. The latter two have their own command contracts; they are not subcommands of `leap`.

## Desktop execution

On macOS, the native desktop path uses CuaDriver for screen/accessibility observations and input operations. Platform permissions are granted separately in System Settings.

```bash
brew install trycua/tap/cua-driver
leap host doctor
```

This installs software on your machine. Review it as a separate setup step; do not confuse it with the read-only quickstart. Without native desktop control, use `--mock-host` for chat/coding workflows and inspect the actual tool catalog.

## Hardware SDKs

RealSense and Piper transports are discovered through entry points and import `pyrealsense2` and `pyAgxArm` only when opening a device. Install compatible vendor bindings **on the node physically connected to that device**, not automatically on the host.

ROS2 is not a pip extra: `rclpy` comes from the ROS2 environment. Transport availability depends on the owner's runtime environment.

## Upgrade without a stale runtime

Use compatible versions on the host and hardware node. After an authorized upgrade, restart the relevant runtime and inspect its reported version and capabilities. A node restart has physical consequences described in [Deployment](../../hardware/deployment/).
