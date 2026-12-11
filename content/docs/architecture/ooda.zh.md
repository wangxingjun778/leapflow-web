---
title: OODA 与执行循环
weight: 4
---

Observe → Orient → Decide → Act 将持续观察与模型决策分开。只有与任务相关的输入进入推理；行动结果重新成为观察。

## 为什么分离观察与推理？

桌面或工作单元产生观察的速度可能高于模型使用它们的速度。Observe 获取并保留信号；Orient 结合任务解释信号，判断是否需要推理。高频原始硬件读数保留在设备附近。推理—工具—结果循环可以在 Decide 与 Act 内运行，但不拥有整个观察生命周期。

| 阶段 | 职责 |
|---|---|
| Observe（观察） | 接收已准入的信号和行动结果 |
| Orient（定向） | 解释证据、环境、风险与任务要求 |
| Decide（决策） | 选择答案、工具、计划或干预请求 |
| Act（行动） | 按声明策略派发操作，并将结果返回观察 |

## 一个循环，多种输出

`OutputSink` 将输出传输与执行分离。`BufferSink` 收集响应，`StreamSink` 发布事件。RPC 等输出转发复用相同的提示、工具和恢复语义。子智能体共享执行模型，但具有隔离的轮次帧和预算。

六个委托组件分别承担职责：

| 组件 | 职责 |
|---|---|
| `PromptAssembler` | 上下文与 PCD 计划 |
| `CalibrationManager` | 预算、前缀提交与调优 |
| `SkillDispatcher` | 技能匹配与教学命令 |
| `SessionPersistence` | 加载、保存与记忆预取 |
| `LearningBridge` | 情节、观察与学习记录 |
| `ToolDispatchEngine` | 目录、并发、护栏与热重载 |

## 不同时间尺度上的反馈

{{< diagram name="leapflow-ooda-loops" wide="true" alt="获取、执行和演化循环交换证据与信任反馈。" caption="嵌套循环表示职责。调度取决于配置与证据，而非统一固定频率。" >}}

获取解释示范，执行处理当前任务，演化跨尝试评估保留的证据与需求。三种循环不必同时启用。获取阶段的草稿或回顾判断不授予物理执行权。

参见[自适应审议](../adaptive-depth/)、[恢复](../safety/)及[学习与演化](../evolution/)。
