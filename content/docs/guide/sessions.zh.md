---
title: 会话与 leapd
weight: 4
---

守护进程是共享基础设施；会话身份属于创建它的客户端。

## 运行模式

```bash
leap
leap --no-daemon --mock-host
LEAPFLOW_DAEMON=0 leap --mock-host
LEAPFLOW_PROFILE=work leap
```

对话与交互模式通常连接或启动当前配置档案的 `leapd`。守护进程不可用时可回退到进程内运行，其持久化与集成条件可能不同，应检查状态。

每个配置档案拥有配置、凭据、数据库和守护进程。不同工作区的多个 TUI 可以共享配置档案，但不共享会话身份。

## 查看与恢复

```text
/session
/session pin SESSION_ID
/session archive SESSION_ID
```

显式恢复：

```bash
leap --resume SESSION_ID
```

应从原工作区恢复。会话绑定首次请求的工作区，跨工作区复用被拒绝。新客户端不能继承其他客户端最近活跃的会话。`leap skills sessions` 列出技能与教学会话，并非 `/session` 的替代。

## 守护进程生命周期

```bash
leap daemon status
leap daemon start
leap daemon stop
leap daemon restart
```

停止或重启可能中断同配置档案的其他客户端，应协调运行任务与待审批请求。`--force` 是显式升级操作，不是常规恢复步骤。`/attach [REQUEST_ID]` 重新连接仍存活的轮次，不启动新任务或授予新权限。

## 并发验证

在两个不同工作区打开终端，使用同一配置档案，各运行一个短任务，再独立检查 `/status` 与 `/usage`。每个客户端应保持自己的会话、历史、上下文使用量与任务控制。共享仪表板可以聚合多个会话，但会话视图只能报告选中的会话。取消一端任务不应取消另一端；重启共享守护进程可能影响两端。

完整流程参见[并发会话实验](../../../blog/concurrent-tui/)。显式跨工作区恢复时应回到原工作区；新客户端意外报告外来会话时，应保留脱敏诊断并报告隔离缺陷，反复创建客户端不是可靠修复。
