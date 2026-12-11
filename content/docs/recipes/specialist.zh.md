---
title: 添加只读 Specialist
weight: 2
---

目标是让智能体咨询独立 serving 的决策模型，获得结构化建议，不让模型执行动作。

## 前提与声明

需要由你管理的可达 OpenAI-compatible endpoint，以及运行时支持的 task。通过 `model_describe` 检查 schema。

在 workspace 保存 `specialist.yaml`：

```yaml
schema_version: 1
provider: openai
base_url: http://localhost:8080/v1
model: your-served-model
task: decision
auth: {mode: none}
output: json_text
processing_location: unknown
limits:
  deadline_s: 5
  attempts: 1
  max_inflight: 1
  max_queue: 0
```

| 字段 | 意义 |
|---|---|
| `task` | 选择必须满足的 schema，不匹配时拒绝 |
| `processing_location` | `unknown` 拒绝敏感媒体/证据，真实本地处理才声明 `local` |
| `limits` | deadline、尝试与队列边界，服务慢时明确返回不可用 |
| `auth` | 凭据使用 `secret://profile/...`，不内联密钥 |

```bash
leap config llm services set chooser --file specialist.yaml
leap config llm services show chooser
leap config llm services check chooser
```

声明保存到 profile，不接受 workspace override。无 fixture 的 `show`、`check` 仅本地检查。非 loopback endpoint 还需 `allow_remote: true` 和正常出站审批。

## 解读检查

无 case 文件只验证声明，不证明 endpoint 可用或输出质量。有意测试时检查 `check --help`，准备符合 schema 的合成 case。`--case FILE` 可能经审批调用 endpoint，成功仅建立已测试 API 子集，不证明 policy 就绪或物理安全。

`model_describe` 返回缓存可用性与 schema；`model_query` 返回只读决策、定位/抓取建议、假设预测或回顾评估。artifact 的范围和过期必须检查，结果不是可执行指令。

## 限制与清理

它不替换主聊天模型，`/model` 仍选择 primary provider；不授予运动，物理执行仍经 `hw_skill_*`、`policy.run`。loopback proxy 可能转发云服务，不能据此证明 locality。配置不启动 serving 或下载模型。

临时评估后恢复原启用状态或移除声明，再确认 live 列表。禁用撤销旧 handle，重新启用不恢复迟到结果。
