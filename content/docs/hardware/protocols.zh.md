---
title: HCP 与 LHP
weight: 1
---

HCP 描述设备的操作契约，LHP 访问设备所属节点。两者将操作语义与网络路由分离，使本地和远端设备使用相同接口。

{{< diagram name="leapflow-hardware-stack" wide="true" alt="YAML 设备描述通过 HCP 接入本地与多节点 LHP 网络。" caption="设备声明与多节点网络。每个节点管理自己的设备组，本地部署是单节点情况。" >}}

## HCP：Hardware Context Protocol

| 部分 | 描述 |
|---|---|
| 声明 | 通道、单位、限值、互锁、验证与信任 |
| 操作 | `open`、`close`、`read`、`write`、`probe`、`halt` 六个方法 |

`hc.v1` 设备声明是人工维护的持久资产，位于配置档案的 `hardware/devices/`。运行时不重新生成这些承载物理限值的文件。

## LHP：LeapFlow Hardware Protocol

LHP 以 JSON Lines 在主机与节点间传送 HCP 请求，承担发现、路由和状态聚合。协议 v2 支持当前交互，并保留 v1 兼容性；连接前检查两端版本。它不同于用于上下文语义桥接的 LLM–Hardware Protocol。

帧通过有界请求与响应交换，不是无限推送流。新鲜度按帧记录。跨节点共享帧需要工作单元的 `share_frames` 与主机的 `hardware.share_frames` 同时启用。

{{< diagram name="leapflow-hardware-access" wide="true" alt="检查后的任务请求形成 HCP 操作，通过 LHP 到所属节点执行，再返回观察与结果。" caption="设备操作流程。节点独立复核执行条件，任务所需观察返回认知路径。" >}}

## 南向适配

| 类型 | 作用 |
|---|---|
| `lhp` | 远端节点 |
| `ros2` | Unix socket 侧车，将主题、服务、行动映射为 HCP |
| `robot_arm` | 机械臂操作 |
| `model_service` | 将策略或感知服务作为 HCP 设备 |
| `mcp` | 外部工具服务器 |
| `media`、`host` | 摄像头、麦克风与主机资源 |
| `python` | 进程内外部驱动工厂 |
| `mock`、`simulated` | 测试与实验配置 |

厂商 SDK 安装在实际打开设备的节点。发现不打开摄像头，也不授权运动。新协议通过适配器、注册、生命周期和测试接入。

## 控制层级与写入模式

主机承担任务推理与审阅，所属节点承担技能规划、感知及有界执行，固件或控制器承担伺服和设备保护。具体频率由设备和配置确定。

- `permit_required`：默认模式，验证绑定请求或运行摘要的 Ed25519 单次许可，包括随机数、受众与有效期。
- `observe_only`：拒绝执行写入。
- `trusted_v1`：明确选择的兼容模式，不验证许可；设备限值仍生效。

连接认证、设备确认、行动同意与控制租约是不同边界。`hw_actuate` 处理单次写入；`hw_skill_run` 处理计划或预览与运行摘要。复用预览节省规划，但不绕过同意或节点准入。`dry_run` 不派发行动。

结果保留真实副作用。超时或断连不证明写入未发生；`UNKNOWN` 要求先验证。停止按设备声明执行受控保持；缺少新鲜状态时，不发送推测目标。
