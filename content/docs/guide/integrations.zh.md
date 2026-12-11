---
title: 网关、应用与 MCP
weight: 8
---

网关会话、应用 action pack 与 MCP 工具是不同集成边界。协议 schema 不自动赋予工具信任。

## 网关会话

网关将平台会话连接到有作用域的 LeapFlow 会话。可用选项包括飞书、钉钉、Telegram、webhook 与 API server，具体事件、认证及回复语义由平台决定。凭据、可选依赖与平台配置是前提；收到事件不证明回复通道可用。

```text
/gateway
```

入站事件先分类，再检查隐私和会话作用域。消息或回调可能触发任务，生命周期与仅记录事件默认不启动模型轮次。自身消息、重复和越界事件被排除。出站发送具有外部副作用；超时后应先确认是否已经送达。

## App Connector

```text
/app list
/app status PLATFORM
/app actions PLATFORM
/app events status PLATFORM
```

按安装版本的配置指南与实时操作目录选择功能。`/app connect PLATFORM` 通过审批创建连接，`disconnect` 保留配置，`remove` 删除连接。行动可用性与持续订阅健康需分别检查。

## MCP 客户端

LeapFlow 发现并调用已配置 MCP 服务器的工具。未标注工具在默认 `mutating_only` 策略下保守评估；只读标注影响判断，但不是普遍信任。

```bash
leap config list mcp
```

```text
/tool
/doctor
```

MCP 故障与 CuaDriver 故障不同。检查对应服务器命令、端点、认证、生命周期与 schema，不应假设 `leap host doctor` 检查所有 MCP 集成。服务器的启动和部署要求以其自身文档为准。

## 私有边界

检查连接可访问的账户、会话和工作区。敏感记录证据保持私有作用域，不进入共享记忆。导出诊断前移除凭据和用户内容。
