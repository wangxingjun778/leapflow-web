---
title: 硬件与技能扩展
weight: 4
---

硬件扩展声明设备、提供 transport，或实现使用声明能力的技能。包安装只使扩展可发现；设备配置、节点依赖、资格验证和适用同意是独立前提。

## 选择接口

| 新增职责 | 实现 | Entry-point 组 |
|---|---|---|
| 设备发现与通道声明 | `HardwareContextProvider` | `leapflow.hardware.providers` |
| 单设备命令传输 | `HardwareTransport`：`open`、`close`、`read`、`write`、`probe`、`halt` | `leapflow.hardware.transports` |
| 可产生图像帧的设备 | 可选 `FrameTransport` | `leapflow.hardware.transports` |
| 节点侧行为 | `NodeSkill` | `leapflow.hardware.skills` |
| 帧持久化 | `FrameStore` | 显式注册 |

声明通道可成为 LeapBoard 预览或控制，无需另写 board 代码。就绪前提由设备声明，不硬编码进技能。

## NodeSkill：计划与执行

`plan(ctx, args) -> SkillPlan` 与 `execute(ctx, plan) -> SkillOutcome` 分离。规格声明名字、参数 schema 和观测/执行效果。签名描述契约，不是完整插件。

planning 观察场景、校验参数、返回不可变计划，不写执行器。plan digest 将审阅绑定精确内容。execution 在设备附近重新检查本地安全并返回结果，permit 要求取决于 write mode。

技能使用提供的 scene、frame、motion 接口。设备连接和 vendor SDK 属于 transport，使技能可用于其他兼容设备。

## 可选规划扩展

| Protocol | 职责 |
|---|---|
| `PreparedPlanningSkill` | 准备不可变任务，进行有界并行评价 |
| `PlanningAlternativesSkill.alternatives` | 不可行请求后的有界任务等价替代，`planning.auto_variants` 默认启用 |
| `PlanConfirmationSkill.confirm` | 封存选定计划前的只读 live 检查 |
| `ProvidingSkill.provides_in` | 与列出技能的 workcell 相关的能力提供 |

替代方案遵守相同同意、write mode、freshness 和 lease，不扩大权限。

## 效果、lease 与结果

- 只有写执行器时声明 `EFFECT_ACTUATE`。只读技能无需运动 permit，仍遵守 lease 和 freshness。
- `hw_skill_label` 标记 episode 结果。run 成功表示技能自身检查通过，不证明任务成功。
- 分类 `SkillError` 映射为 `FailureEnvelope` 并保留副作用状态，失败执行重复前先核实。

vendor 依赖安装在设备拥有节点，打开设备时按需加载。缺依赖报告可恢复失败。先验证发现与只读通道，再进行已批准的 commissioning；安装 driver 不证明硬件就绪。
