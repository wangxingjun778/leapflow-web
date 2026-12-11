---
title: 信号与 Gateway 扩展
weight: 3
---

信号扩展提供观测，不另建通往推理或内存的入口。已交付事件使用无状态转换，长期连接使用拥有持续观测资源的活跃信号源。两者遵守共同准入与范围控制，图像、消息和测量仍保留领域处理。

## 无状态 SignalSource

无需持有资源即可把事件转换为信号时，使用 `SignalSource`。

| 成员 | 职责 |
|---|---|
| `channel_id` | 主通道，由 `signal_channels` 控制 |
| `event_types` | 可处理的原始事件类型 |
| `bypasses_privacy` | 观察用户内容时必须为 `False` |
| `transform(event_type, payload, context)` | 返回 `InteractionSignal` 或 `None` |

转换上下文含时间、应用身份、启用通道和隐私应用。连接、订阅和后台状态不属于转换函数。

## 长期 ActiveSignalSource

监听、轮询、webhook 和设备 feed 使用 `ActiveSignalSource`。

| 成员 | 契约 |
|---|---|
| `source_id`、`channel_id` | 身份与控制通道 |
| `start(emit)` | 调用一次并尽快返回，长期工作由任务/线程承担 |
| `emit(signal)` | 线程安全、非阻塞，队列溢出时可能丢弃 |
| `stop()` | 拆除时调用，幂等，默认 shutdown timeout 5 秒 |

阻塞 I/O 不在事件循环执行；使用提供的 emitter，不直接改共享观测状态。丢弃构成证据覆盖缺口，不声称完整采集。当前生命周期由 active-source/perception 管理，不假定普遍接入 `PluginFiber`。

## Gateway adapter

平台集成扩展 Observe/Orient 边界。实现 `GatewayAdapterPlugin` 的身份、显示名、配置 schema 和 `create_adapter(config)`，经 `leapflow.gateway.adapters` 或显式注册发现。返回的 adapter 实现 `PlatformAdapter`，声明真实消息能力。manifest 说明凭据、设置和选项。

可选平台包括飞书、钉钉、Telegram、通用 webhook 与 API server，可用性取决于依赖和配置。

- 入站 `BackendEvent` 归一化并分类。消息可进入 Decide；生命周期和普通信号默认只存储/路由；自消息、重复与越界忽略有明确原因。
- 短期 `ExecutionBackend` 与长期 `BackendEventSource` 分离，不把轮询置于操作 backend。
- adapter 拥有认证、发送语义、schema 归一化；core 拥有审批、audit、会话隔离与内存集成。
- vendor scope、认证命令、控制台 URL、错误 JSON 和恢复流程留在平台包或 action pack。

## 验证

分别测试交付、去重、隐私排除、范围隔离、重连、队列溢出和有界关闭。行动消息可启动任务，生命周期或私有记录不应默认触发 LLM。

入站与出站分别验证。模拟发送超时，确认非幂等重发前核实交付。保留脱敏结果；连接成功不能证明路由正确。
