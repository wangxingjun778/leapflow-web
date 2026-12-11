---
title: 功能可用性与限制
weight: 5
---

能力是否适合任务取决于安装版本、profile 配置、依赖、模型服务与设备。先检查实际安装：

```bash
leap --help
leap doctor
leap config sources
leap hw list
```

TUI 的 `/tool`、`/plugin` 显示 live 目录。基础运行时要求 Python 3.10+，可选 CUA sandbox 要求 Python 3.11–3.13。

## 可用性标签

| 标签 | 含义 |
|---|---|
| 可用 | 支持的用户工作流，仍有本地前提 |
| 需启用 | 需要开关、依赖或显式权限 |
| 预览 | 在说明边界内受监督评估 |
| 需外部设置 | 服务/设备须独立部署与验证 |

## 能力与前提

| 能力 | 状态 | 要求与限制 |
|---|---|---|
| TUI 与共享 daemon | 可用 | 会话/workspace 隔离 |
| 上下文与内存 | 可用 | 容量与 cache 指标依赖 provider |
| 实时示范学习 | 可用 | 观测后端与 OS 权限；hub 分享需可选依赖 |
| 视频学习 | 可用 | 主多模态模型、证据准入、`ffmpeg`/`ffprobe`；结果需审阅 |
| 回顾反馈 | 可用 | 保留会话证据与合格 evaluation 服务，修订仍为建议 |
| 协作集成 | 可用 | 凭据、应用设置、允许的会话范围 |
| App connector 与 MCP | 可用 | connector 设置与动作审批 |
| LeapBoard | 可用 | 默认启用，设备页面依赖声明 |
| 能力演化 | 需启用 | 默认关闭，需 live resolution、校验、审批 |
| 工作流 copilot | 预览 | 预测设计，显示 overlay 尚待实现；见[设计](../../architecture/workflow-copilot/) |
| 硬件发现与节点技能 | 可用 | 检查需声明及可达节点；写还需验证、commissioning、同意 |
| 相机预览 | 可用 | capture 权限与兼容绑定，编码依赖 `vision` |
| 标定 | 可用 | 合适观测，solver 使用 `leapcalib` |
| Robot policy 与 episode | 预览 | `robot` 依赖、外部 serving、部署与 embodiment qualification |
| 模型 serving 与离线训练 | 需外部设置 | 配置不下载模型、不启动 serving、不资格验证物理执行 |
| 插件生成 | 需启用 | 生成服务，候选从 `DRAFT` 开始 |
| 第三方 sandbox | 可用 | 适用隔离策略与声明权限 |
| Benchmark | 需启用 | `benchmark` extra 与场景 |
| LeapSpace | 需启用 | `leapspace` extra 与兼容沙箱 |
| ROS 2 transport | 需启用 | 带 `rclpy` 的兼容 ROS 2 环境 |

## 解释结果

保存技能只建立可审阅流程。teacher 对保留证据给出判断。声明匹配建立候选能力。成功执行或性能提升还需独立证据。

- 稀疏媒体可能缺少力、几何、遮挡区间与终态。
- 当前物理条件需要新鲜观测与操作专用标定。
- 插件信任、技能成熟度、通道信任范围独立。
- 远端服务需真实处理位置声明与披露同意。
- 依赖安装或接口通过不证明 workcell 就绪。

继续阅读[快速开始](../../getting-started/)、[技能](../../guide/skills/)、[硬件接入](../../hardware/onboarding/)与[评估](../benchmarks/)。
