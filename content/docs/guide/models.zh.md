---
title: 模型与只读专用服务
weight: 5
---

主对话模型驱动智能体循环。可选 specialist 服务提供结构化只读建议或感知输出，不替代对话模型，也不执行生成的行动。

## 主模型

基础安装支持 OpenAI 兼容传输与 Anthropic Messages 原生传输，由端点发现选择。模型名称相同不能证明 API 格式相同。

```bash
leap config llm show
leap config list llm
```

TUI 的 `/model` 检查或切换模型。上下文、重试与端点配置应符合实际服务。供应商提供相应字段时，`/usage` 显示 token 与缓存指标。

## 专用服务声明

已有独立运行的 OpenAI 兼容决策模型时，保存 `specialist.yaml`：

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

```bash
leap config llm services set chooser --file specialist.yaml
leap config llm services show chooser
leap config llm services check chooser
```

不带 fixture 的 `show` 与 `check` 仅本地检查，不探测端点。声明不证明可用性、正确性、处理位置或原生模型头支持。

凭据使用已有密钥库引用：

```yaml
auth: {mode: secret, ref: secret://profile/models/chooser}
```

非 loopback 端点需要 `allow_remote: true` 与正常出站审批。本地代理地址不能证明推理在本机完成。

## 显式端点检查

`check --case FILE` 使用当前工作区中有界的合成 fixture，可能在审批后调用端点。结果仅支持所测 API 与 schema 子集，不证明策略或物理就绪。参见[专用模型服务示例](../../recipes/specialist/)。

## 工具与证据同意

| 工具 | 职责 |
|---|---|
| `config_model_service` | 经配置审批管理声明与检查 |
| `model_describe` | 缓存可用性与任务 schema |
| `model_query` | 只读 grounding、抓取、决策建议、假设预测与回顾评估 |

Artifact 是调用者所属的会话缓存 ID，不是路径、URL 或内嵌 base64。生成调用保持为数据。物理策略执行仍经 `hw_skill_*` 与 `policy.run`。

处理位置未知时拒绝敏感媒体与证据。远端处理区分文本同意与证据同意。声明为本地的 loopback 服务可以共享适当作用域的同意，但必须如实描述实际处理位置。

## 禁用与撤销

```bash
leap config llm services disable chooser
leap config llm services enable chooser
leap config llm services permissions chooser
leap config llm services revoke chooser
leap config llm services unset chooser
```

禁用保留声明与发现，但拒绝新调用并撤销旧 handle。重新启用后迟到结果不能恢复权限。禁用不停止外部推理进程；撤销仅移除同意，不禁用服务或改变主模型。

此配置入口不自动下载模型、启动推理引擎、部署服务或完成原生及机器人形态资格验证。
