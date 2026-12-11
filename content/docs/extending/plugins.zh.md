---
title: 编写工具插件
weight: 1
---

工具插件通过声明接口增加智能体可调用的操作，说明输入、输出及可能产生的效果。运行时提供发现、审批、执行策略与生命周期管理。长时间观测应使用[信号源](../signals-and-gateways/)，设备访问应使用[硬件扩展](../hardware/)。完整契约见[插件开发规范](../plugin-development/)。

## 定义接口

以下为接口示意，不是完整安装示例：

```python
@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str
    category: str
    tools: list[ToolMetadata]
    dependencies: list[str]

    def bind_runtime(self, **deps: Any) -> None: ...
```

使用唯一 `plugin_id`，分类与工具元数据一致。声明所需运行时依赖，接受额外关键字参数，不假定所有服务均存在。

## 描述工具

`ToolMetadata` 是 schema 和 handler 的唯一来源。

| 字段 | 职责 |
|---|---|
| `name`、`description` | 标识操作及任务意义 |
| `parameters_schema` | JSON Schema 输入校验 |
| `handler` | 执行声明操作 |
| `mutates_state` | 是否改变状态 |
| `execution_policy` | 批次执行与失败行为 |
| `x_leapflow.category` | 发现与上下文选择分组 |
| `x_leapflow.risk_level` | 操作风险 |
| `x_leapflow.disclosure` | `bootstrap` 或默认 `on_demand` |

`to_openai_schema()` 生成函数调用 schema，将非空执行策略和变更声明纳入元数据。生成的元数据必须是含 `category`、`risk_level` 的字典。schema 无效、handler 不可调用，或变更缺少必要审批/幂等声明时，校验拒绝。披露不由风险或 schema 大小推导。

| 策略 | 含义 |
|---|---|
| `read_only` | 只读操作 |
| `mutating_idempotent` | 重复应用收敛 |
| `mutating_once` | 一次性变更，失败后需核实 |
| `external_side_effect` | 外部效果可能不确定 |

未声明策略按外部副作用处理，不能从工具名推断。远端调用还需处理数据披露同意。

## 安装与检查

profile 安装使用相应插件命令或 `plugin_install`，来源可为本地包或 marketplace。候选以 `DRAFT` 开始，使用前执行适用校验与隔离策略。

```text
/plugin
/tool
```

需求驱动准入下，注册和可调用性不同。精确 schema 可在当前回合激活，但审批、信任和输入校验仍然生效。

## 绑定与调用方所有权

在 `dependencies` 声明服务，经 `bind_runtime` 接收可用依赖。导入时不执行 I/O、不打开客户端、不加载大型可选 SDK、不捕获全局配置。

```python
from typing import Any

class ExampleBinding:
    dependencies = ["settings", "file_read_gate", "effect_scope"]

    def bind_runtime(self, **deps: Any) -> None:
        if "settings" in deps:
            self._settings = deps["settings"]
        if "file_read_gate" in deps:
            self._read_gate = deps["file_read_gate"]
        if "effect_scope" in deps:
            self._scope = deps["effect_scope"]
```

内存、gateway、模型、学习存储、能力目录和审批服务的可用性取决于运行时组合。依赖名不是权限 grant。

会话敏感操作使用当前 `ToolExecutionContext`，不读取模板 engine 或最近活跃会话。其回调提供当前调用方的能力、进度、研究笔记、证据和子任务 runner。`tool_describe(include_observations=True)` 显式检索范围内历史；普通描述不检索。`session_detail(message_ids=[...])` 最多选择 32 个精确消息并报告截断。缺失证据不能用其他客户端数据代替。

委派复用统一循环，在新的子会话中保持独立 prompt、内存、压缩和分发状态。只传递显式委派上下文，不继承父 artifact 或审批权限。`delegate_task` 返回持久子身份、工具调用和终态；成本汇总不转移证据权限。

## Handler、失败与清理

使用返回结构化结果的异步 handler；公共适配器支持关键字或规定的单字典参数，以及空参数调用。预期拒绝使用类型化失败，意外内部缺陷交给恢复边界。遥测不能使回合失败，也不能将本地记账缺陷解释为 provider 故障。

平台动作使用 `ActionDescriptor.platform_action(...)` 与 `external_side_effect`。descriptor 负责审批，策略负责重复抑制、批次停止和不确定效果报告。错误不证明发送或变更未发生。幂等变更可收敛，一次性或不确定效果先核实。

订阅、任务、连接和动态注册由创建它们的 `EffectScope` 释放。vendor 依赖留在适配器中，后台观测不能置于短期工具调用。公共 API 使用类型注解，注释用英文，异常类型明确。

## 发现与 reload

顺序为发现 → 注册 → 绑定 → 发布 → 激活 → 回合快照 → 治理分发 → 使用/信任记录。

- 工具支持内置包、profile 文件、marketplace 和显式注册，没有 setuptools entry-point 组。
- profile 文件在 `~/.leapflow/profiles/PROFILE/plugins/`，启动时尊重禁用设置并重新发现。
- 有依赖 fiber 等待 provider；隔离候选在提升前不发布 live handler。
- 每回合固定自己的目录/handler 快照；reload 更新后续回合，但旧资源可能已经释放。快照不保证在途操作完成。

`agent.admission_policy: demand_driven` 首先暴露 `self_describe`、`tool_search`、`tool_describe`、`capability_expand` 和必要紧急控制。已知名字可直接描述；`activate_tools` 在调用方目录内解析，不接受任意 schema。

技能依赖或当前校验计划可预加载精确工具，后续仅保留同一会话已用工具，不按分类预加载。未加载工具返回 `capability_unavailable` 与发现路径。`legacy` 只回退披露，不改变所有权或审批。

`ToolExecutionPipeline` 支持前后 waterfall hook。动态 interceptor 影响共享进程，必须显式 unregister 或登记 undo，不假定自动 scope 移除，也不另设平行审批路径。

## 分发与兼容性

manifest 声明名字、语义版本、作者、描述、入口、类型、依赖和最低版本。SHA-256 证明字节身份，Ed25519 签名结合受信任公钥证明来源；签名 payload 为 `name|version|entry_point|checksum_sha256`。两者均不证明行为安全。

兼容性检查在 marketplace 文件写入前检查声明、分类、接口、依赖、执行模型和安全。`COMPATIBLE` 仍需后续校验，`ADAPTABLE` 只报告适配要求，`PARTIAL` 只支持所报告子集，`INCOMPATIBLE` 拒绝。附带 HTTP server 是原型。

生成使用已配置 LLM 和生成开关。preview/dry-run 用于无安装检查，具体选项见当前帮助。提案安装审批绑定精确 artifact、身份、需求和变更。使用 live `plugin_remove` 清理实例；文件 uninstall 不清理运行 fiber。

## Provider、选择策略与历史证据

主 provider 宣告实际 streaming、tools、vision、thinking、context 和凭据轮换支持，保留 `inference_call_id` 与 token/cache 用量。不透明 provider 标记 `call_boundary`，内部尝试数和缺失 token 保持未知。记账不改变重试行为，私有 receipt 不含 prompt/图像。

选择策略仅接收已过滤非空候选，不交易硬约束，解释探索原因。`RewardSignal.value=None` 表示未知，不是失败。通过 `PolicyDeps.stats_store` 持久化状态，选择读取在热路径，观测写入在冷路径。策略不执行工具，也不授予审批豁免。

有限媒体 resolver 经 `media_source_resolvers`、`settings`、`effect_scope` 注册并登记 undo。每次导入固定 resolver 身份，撤回不回退其他适配器。保留精确区间、digest、所有权、脱敏来源与全部 acquisition bytes；HTTP 派生目标仍需网络策略和同意，不授权凭据、DRM 绕过、抓取、自动安装或运动。

任务技能声明 `metadata.leapflow.task_contract`、`path: task.json` 和精确 SHA-256。描述性 companion 不是 TaskGraph；激活冻结已校验双文件，声明的缺失/不匹配拒绝。`media_learning.skill_reference(...)` 只解析当前任务的调用方历史 handle，digest 不提供访问、新鲜状态或出站权限。

历史细化局限于原区间；可选 live alignment 仅观察获准只读 workcell 图像接口。拒绝保留缺口，不启动标定或替代访问。补充贡献进入精确基础版本的审阅队列，reinforcement 不改文档或成熟度。

## 验证流程

1. 检查 schema 与依赖发现。
2. 运行有界只读/合成用例。
3. 测试无效参数、超时、取消、reload 和清理。
4. 在窄范围内审阅受监督变更。
5. 独立验证实际效果并保留不确定状态。

继续阅读[生命周期与信任](../lifecycle/)和[验证与变更管理](../../reference/development/)。
