---
title: 故障排查
weight: 9
---

从只读证据开始。重启、升级、修改声明与物理行动是有独立影响的修复步骤，不是自动诊断。

## 有界快照

```bash
leap doctor
leap config sources
leap daemon status
leap host doctor
```

在受影响会话检查 `/status`、`/usage`、`/tool` 与相关 `/gateway`。分享前脱敏 token、访问 URL、用户内容与设备标识。

## 常见症状

| 症状 | 首先检查 | 后续处理 |
|---|---|---|
| 缺少 API key | `leap config llm show`、当前配置档案 | 用 `leap config llm key` 保存 |
| 模型或上下文不符 | 有效配置与端点能力 | 配置实际模型与限值 |
| CuaDriver 不可用 | `leap host doctor`、系统权限 | 完成桌面配置，或对非桌面任务使用 mock host |
| MCP 不可用 | 服务器生命周期、认证、配置 | 修复对应集成 |
| 配置未生效 | 来源、作用域、重载元数据 | 消除覆盖或执行获准重载 |
| Board 为空或上下文不变 | 会话、连接、版本 | 对比同会话状态并报告差异 |
| 设备可见但不可写 | 确认摘要、halt、互锁 | 完成确认，不降低准入条件 |
| `permit_required` | 签发者公钥、节点日志 | 配置正确签发者，不降级写入模式 |
| 相机忙 | 当前采集或预览所有者 | 通过相应生命周期释放 |
| 目标或标定过期 | 帧时间、mount/TCP/intrinsics 版本 | 更新受影响观察或标定 |
| 运动超时 | 当前设备状态与副作用判断 | 先验证，不盲目重复 |
| 内部缺陷 | 完整 traceback 与审计 | 报告或修复本地缺陷，不轮换供应商凭据 |

## 停止语义

- `/cancel` 取消轮次，不证明物理停止。
- `leap hw estop DEVICE_ID` 无普通审批延迟地调用 halt，检查 `stop_effect` 与 `stop_verified`。
- `leap hw stop` 停止本地节点运行时，不停放或关闭机器人，也不证明断连后物体保持。
- `leap daemon stop` 改变主机守护进程，不停止节点或固件。

节点退出后远端控制、监测与 deadman 不可用。保持设备有人照看并遵循物理安全流程。

## 保留证据

报告应包含版本、工作流、作用域、最小复现、失败类别与脱敏 traceback。区分拒绝、执行失败、不确定副作用和已确认 no-op。使用支持的状态命令，不直接打开运行时管理的存储，以免造成锁冲突或误导诊断。
