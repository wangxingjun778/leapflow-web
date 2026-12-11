---
title: 安装
weight: 1
---

先安装基础运行时，再按工作流加入依赖。软件安装、平台权限和硬件资格验证是独立步骤。

## 基础运行时

```bash
python -m pip install leapflow
leap --help
```

要求 Python 3.10+。基础安装包含 OpenAI 兼容客户端、Anthropic Messages 原生客户端、MCP 客户端、DuckDB、TUI 与基于 `aiohttp` 的 LeapBoard。安装成功不代表桌面或硬件已就绪。

## 可选依赖

| Extra | 用途 | 边界 |
|---|---|---|
| `web` | 更完整的网页正文提取 | 基础版本已有网页获取 |
| `hub` | ModelScope 技能 Hub | 可选外部服务 |
| `huggingface` | Hugging Face Hub | 可选外部服务 |
| `vision` | NumPy、OpenCV `<5` | 相机处理与预览编码，不含厂商 SDK |
| `leapcalib` | 数值标定 | 计算能力发现不授权采集或激活 |
| `robot` | Torch、串口、图像与策略依赖 | 安装在需要执行策略或设备操作的位置 |
| `benchmark` | Gymnasium 与数据集依赖 | 独立资格验证工具 |
| `leapspace` | PyQt6 与可选 CUA sandbox | sandbox 依赖支持 Python 3.11–3.13 |
| `dev` | Pytest、Ruff、xdist、coverage | 仅用于开发 |

```bash
python -m pip install 'leapflow[web]'
```

软件包提供 `leap`、`leap-bench` 和 `leap-calib`。后两者不是 `leap` 子命令。

## 桌面执行

macOS 原生桌面路径通过 CuaDriver 获取屏幕、辅助功能观察和输入操作。系统权限需在系统设置中单独授予。

```bash
brew install trycua/tap/cua-driver
leap host doctor
```

该步骤安装本机软件，独立于只读快速开始。不需要桌面控制时，可用 `--mock-host` 执行对话与代码任务，并检查实际工具目录。

## 硬件 SDK

RealSense 与 Piper 传输通过 entry point 发现，仅在打开设备时导入 `pyrealsense2` 与 `pyAgxArm`。兼容的厂商绑定应安装在物理连接设备的节点，而非自动安装到主机。

ROS2 不是 pip extra；`rclpy` 来自 ROS2 环境。传输能否使用取决于设备所属节点的环境。

## 升级

主机和硬件节点应使用兼容版本。获准升级后重启相应运行时，检查其版本与能力报告。节点重启的物理影响参见[部署](../../hardware/deployment/)。
