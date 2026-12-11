---
title: 能力与扩展选择
weight: 2
---

按新增职责选择扩展：工具执行动作，信号源提供观测，gateway 连接对话，硬件接口描述并操作设备。它们遵守现有权限与生命周期边界。

| 需求 | 扩展 | 公共契约 | 指南 |
|---|---|---|---|
| 智能体可调用操作 | Tool plugin | 输入、输出、效果、执行策略 | [工具插件](../../extending/plugins/) |
| 观测流 | Signal source | 来源、时间、范围内的类型化观测 | [信号与 gateway](../../extending/signals-and-gateways/) |
| 消息平台 | Gateway adapter | 对话身份、入站分类、出站动作 | [信号与 gateway](../../extending/signals-and-gateways/) |
| 模型服务 | Provider 或 specialist 声明 | API、输入能力、处理位置与边界 | [模型](../../guide/models/) |
| 设备描述 | Hardware context provider | 通道、单位、操作边界、互锁 | [硬件扩展](../../extending/hardware/) |
| 设备操作 | Hardware transport | open、close、read、write、probe、halt | [硬件协议](../../hardware/protocols/) |
| 节点侧流程 | Node skill | 计划、lease、同意、进度、取消 | [工作单元](../../hardware/workcells/) |
| 可复用流程 | Skill artifact | 目标、步骤、条件、证据、成熟度 | [技能](../../guide/skills/) |

## 发现与权限

在实际运行安装中检查：

```text
/tool
/plugin
```

```bash
leap hw list
leap config llm services show
```

发现只显示声明接口。执行还依赖启用状态、依赖、输入有效性、同意与当前环境。transport 属于设备拥有节点，模型声明需要独立运行的服务。

## 集成流程

1. 定义任务与所需观测/效果。
2. 声明有界接口、副作用、资源与取消行为。
3. 安装到相应 profile 或节点。
4. 检查发现和只读响应。
5. 验证受监督的有界任务。
6. 保留结果并审阅失败、依赖与权限变化。

观测保留来源和范围，建议动作保持数据直到正常执行路径批准。后台资源在禁用/卸载时停止，信任历史不授权无关动作。可选扩展缺失不应阻断其他能力。

见[生命周期与信任](../../extending/lifecycle/)和[验证与变更管理](../development/)。
