---
title: "插件开发规范"
weight: 5
description: "工具元数据、运行时绑定、发现、受治理执行，以及模型与证据扩展的公共契约。"
---

插件通过显式契约提供有边界的能力。能力声明、运行可用性与执行许可彼此独立。首次集成可阅读[工具插件指南](../plugins/)；状态和管理行为见[插件生命周期规范](../plugin-lifecycle/)。

## 扩展契约

| 职责 | 契约 | 发现或组合方式 |
|---|---|---|
| 智能体可调用操作 | `ToolPlugin`、`ToolMetadata` | 内置包、profile 文件、marketplace 或显式注册 |
| 消息平台 | `GatewayAdapterPlugin`、`PlatformAdapter` | `leapflow.gateway.adapters` 或显式注册 |
| 主模型推理 | `LLMProviderPlugin` | `leapflow.llm_providers` |
| 合格工具选择 | `SelectionPolicyPlugin` | `leapflow.selection_policies` |
| 无状态观测 | `SignalSource` | 信号源注册表 |
| 持有资源的观测 | `ActiveSignalSource` | 活跃信号源管理器 |
| 帧对处理 | `CVProcessor` | 处理器注册表 |
| 帧持久化 | `FrameStore` | 显式注册 |
| 设备声明 | `HardwareContextProvider` | `leapflow.hardware.providers` |
| 设备操作与可选图像帧 | `HardwareTransport`、`FrameTransport` | `leapflow.hardware.transports` |
| 节点侧流程 | `NodeSkill` | `leapflow.hardware.skills` |

这些扩展点采用可运行时检查的 Protocol。主推理接口 `LLMProvider` 仍为 ABC。`ToolPlugin` 没有 setuptools entry-point 发现组。各子系统的生命周期所有者不同，不能由接口风格推断所有扩展均由 `PluginFiber` 管理。

## 工具声明

公共类型位于 `leapflow.plugins.protocol`。以下是接口示意，不是完整实现：

```python
from typing import Any, Protocol, runtime_checkable
from leapflow.plugins.protocol import ToolMetadata

@runtime_checkable
class ToolPlugin(Protocol):
    plugin_id: str
    category: str
    tools: list[ToolMetadata]
    dependencies: list[str]

    def bind_runtime(self, **deps: Any) -> None: ...
```

ID 必须唯一，重复注册被拒绝。分类应与工具元数据一致。`ToolMetadata` 同时拥有处理函数和面向 provider 的 schema。

| 字段 | 契约 |
|---|---|
| `name`、`description` | 稳定的操作标识及任务相关说明 |
| `parameters_schema` | 参数及其边界的 JSON Schema |
| `handler` | 实现所声明操作的可调用对象 |
| `x_leapflow` | 元数据字典；生成工具必须声明 `category`、`risk_level` |
| `mutates_state` | 是否改变状态，默认 `False` |
| `execution_policy` | 执行和失败语义；省略时按外部副作用处理 |

`to_openai_schema()` 生成函数调用 schema，并把非空执行策略和状态变更声明写入 `x_leapflow`。不应另行维护手写的 schema/handler 目录。

| 元数据 | 取值或职责 |
|---|---|
| `category` | 发现与 PCD 分组 |
| `risk_level` | `read_only`、`low`、`medium`、`high` |
| `disclosure` | `bootstrap` 或 `on_demand`，省略为 `on_demand` |
| `schema_cost` | `low`、`medium`、`high` token 成本提示 |
| `requires_approval` | 适用的操作审批要求 |

风险和 schema 大小不隐含 bootstrap 披露。校验拒绝无效元数据、错误 schema、不可调用 handler，以及缺少必要审批/幂等声明的变更操作。

### 执行策略

| 策略 | 失败后的含义 |
|---|---|
| `read_only` | 未声明变更，保留失败分类 |
| `mutating_idempotent` | 重复应用收敛；仍遵循相应恢复策略 |
| `mutating_once` | 一次性效果可能已经发生，重复前先核实 |
| `external_side_effect` | 外部发送或写入可能不确定，保留效果证据 |

平台操作还使用 `ActionDescriptor.platform_action(...)`。descriptor 拥有审批职责；执行策略控制重复抑制、批次停止和不确定效果报告。工具名称不能代替这些声明。`UNKNOWN`、`PARTIAL`、`COMMITTED` 效果阻止盲目自动重放。

### 只读插件示例

示例仅执行本地算术，不请求网络或执行物理任务。注册与安装仍是独立操作。

```python
from typing import Any
from leapflow.plugins.protocol import ToolMetadata

class UnitConversionPlugin:
    plugin_id = "unit_conversion"
    category = "general"
    dependencies: list[str] = []

    def bind_runtime(self, **deps: Any) -> None:
        pass

    @property
    def tools(self) -> list[ToolMetadata]:
        return [ToolMetadata(
            name="millimeters_to_meters",
            description="Convert a length in millimeters to meters.",
            parameters_schema={
                "type": "object",
                "properties": {"length_mm": {"type": "number"}},
                "required": ["length_mm"],
                "additionalProperties": False,
            },
            handler=self.convert,
            execution_policy="read_only",
            x_leapflow={"category": "general", "risk_level": "read_only"},
        )]

    async def convert(self, length_mm: float) -> dict[str, float]:
        return {"length_m": length_mm / 1000.0}

plugin = UnitConversionPlugin()
```

真实适配器还需校验领域输入、返回类型化预期失败，并约束外部调用。单位换算结果不能证明传感器或标定的准确度。

## 绑定、所有权与清理

在 `dependencies` 声明服务，经 `bind_runtime(**deps)` 接收可用的匹配依赖，并接受未知关键字参数。导入阶段不得打开客户端、执行 I/O、加载大型可选 SDK 或捕获全局设置。

常见依赖包括 `settings`、`effect_scope`、文件/桌面/审批 gate、能力目录、内存、gateway、模型服务和学习存储。可用性取决于运行时组合；依赖名不授予其他调用方的数据权限。

会话相关操作使用当前 `ToolExecutionContext`。其回调提供调用方自己的目录快照、进度输出、证据、研究笔记和子任务 runner。共享 daemon 服务与模板 engine 不拥有对话历史或 artifacts。

- 在创建资源的 scope 中登记客户端、订阅、任务、动态工厂、codec 和契约。
- 短期 handle 在 `finally` 中释放，长期效果由 `EffectScope` 管理。
- 动态 interceptor 注册影响进程共享状态，必须显式登记 unregister/undo。
- 预期失败保留来源、分类、可恢复性和效果状态；本地缺陷不是 provider 故障。
- 异步 handler 不得阻塞事件循环。公共调用适配器支持关键字参数、规定的单字典参数和无参调用；不会在内部 `TypeError` 后换签名重试。
- 遥测与可选记账不得改变已完成回合或 provider 重试行为。

## 发现与可调用准入

运行顺序为：发现 → 唯一 ID 注册 → 依赖绑定 → schema/handler 发布 → 激活 → 回合快照 → 受治理分发 → 使用与信任记录。

profile 文件位于 `~/.leapflow/profiles/PROFILE/plugins/`，启动时重新发现并尊重禁用设置。有依赖的 fiber 等待 provider；隔离草稿在提升前不发布 live handler。

`agent.admission_policy: demand_driven` 下，新回合首先暴露发现工具和策略要求的紧急控制。`tool_describe(tool_name="...")` 从当前目录快照激活精确工具。技能依赖或已校验的当前计划可预加载精确工具。后续回合仅保留同一会话使用过的精确工具，不保留整个分类。

注册不等于可调用。未加载工具返回可恢复 `capability_unavailable` 和发现路径。`legacy` 只回退披露行为，不改变所有权与审批。reload 时，当前回合保留已选 handler，但已释放资源仍可能导致失败。快照不是完成保证或重放许可。

## 分发、校验与安全

marketplace manifest 声明身份、语义版本、作者、入口模块、插件类型、需求和最低运行时版本。`checksum_sha256` 绑定字节；Ed25519 签名仅相对于受信任公钥证明来源。签名 UTF-8 payload 为 `name|version|entry_point|checksum_sha256`。

本地源包含 `manifest.json` 和入口模块；HTTP registry 提供列表、manifest 和源码。附带的 HTTP server 是原型，不能视为具备生产认证或限流能力。

| 兼容性结论 | 含义 |
|---|---|
| `COMPATIBLE` | 声明接口匹配，仍需后续校验 |
| `ADAPTABLE` | 需要审阅桥接要求，结论不会构建适配器 |
| `PARTIAL` | 仅报告的子集可用 |
| `INCOMPATIBLE` | 不支持的职责或契约，拒绝安装 |

检查完整报告与 `is_installable()`。转换后的 manifest 不是可执行 bundle，仍需受限发现与 bundle 前置条件。

校验覆盖语法、结构、导入、Protocol 一致性和有界 sandbox smoke 行为。非可信插件默认采用子进程隔离，不获得主机运行时依赖，默认调用超时为 30 秒。这不是通用 CPU/内存配额，也不证明所有输入下行为安全。

插件变更使用集中管理策略，不签发永久 grant。符合条件的 `PRODUCTION` reload 有窄范围豁免，不覆盖安装、rollback、禁用、启用或删除。生成、预览、校验、安装分别报告；提案安装许可绑定精确 artifact、身份、需求和变更。用户主动生成的具体行为以已安装命令帮助为准，不从文字描述推导权限，不把许可复用于改变后的源码。

相关配置包括 `disabled_plugins`、`plugin_generation_enabled`、`plugin_install_dir`、`plugin_marketplace_root`、`plugin_marketplace_url`、`plugin_marketplace_trusted_pubkeys`。live `plugin_remove` 执行实例释放及可选源码删除；底层 marketplace uninstall 仅删除文件。

## 模型与选择策略扩展

### 主 provider

provider 插件声明身份、模型支持、能力与 `create_provider(config)`。应报告实际支持的 streaming、tools、vision、thinking、上下文容量和凭据轮换。wrapper 保留 `LLMChatResponse.inference_call_id`，并在提取领域 payload 前传播已观测 token/cache 用量。

每次尝试共享逻辑 call ID。不透明 provider 记录 `call_boundary`，内部尝试数不完整，缺失用量保持未知。streaming 记账不得跨 yield 持有 ContextVar token。specialist 记账避免重复计入主 provider。私有 receipt 不含 prompt/图像，保持调用方范围。

### 选择策略

`SelectionPolicyPlugin.create(params, deps)` 返回注册表拥有的策略，提供 `select(requirement, eligible, context)`、`observe(requirement, chosen_tool, reward)`。框架传入非空、预过滤候选。策略不能覆盖硬约束；可选 scorer 仅在已组合的路径生效。

内置有 `greedy`、`thompson`、`ucb1`、`bucketed`。只有多个合格候选竞争时学习才有意义。通过 `SelectionOutcome.reason` 解释选择并标记探索。`RewardSignal.value=None` 表示缺信息，不是失败。状态通过 `PolicyDeps.stats_store` 持久化；选择读取在热路径，观测写入在冷路径。策略自身不执行工具，不授予信任或审批豁免。

### 结构化模型服务

specialist 使用 profile-only `llm.services`、`model_describe`、`model_query`，无需为每个模型创建工具。声明与有界检查见[模型与只读 specialist](../../guide/models/)。

| 契约 | 职责 |
|---|---|
| `StructuredModelClient` | 缓存描述、代际固定的获取、拥有的关闭 |
| `ServiceHandle` | 不可变规格/修订、有界调用、关闭 |
| `ServiceCodec` | provider 原生编码与严格结构化解码 |
| `TaskContract` | 输入/输出 schema、语义校验、证据引用、修订、分类 |
| `ModelBackend` | 经现有接口绑定设备侧模型 |

运行时拥有重试、deadline、字节/解压、并发、队列和清理边界。默认 5 秒、一次尝试、一个在途请求、无队列、8 MiB 请求、2 MiB 响应、1,024 输出 token。调用不 streaming，实际人工审批等待不计入推理工作时间。provider 必须支持有界客户端、关闭 SDK 重试和异步释放；不支持时拒绝准入。

`json.v1` 拒绝重复键、过深嵌套、截断、无效输出和 schema 违规。strict wire schema 必须闭合且类型明确；不支持的 schema 在 HTTP 前拒绝，不静默降级格式。仅在领域允许缺省时归一化可选 nullable 字段。契约/provider/codec 身份固定，撤回会使待完成和迟到结果失效。

生成的工具调用仍是数据。未知候选 ID 被拒绝；预测是假设，teacher evaluation 是评估，未校准分数不是概率。物理 `action_chunk` 不能经 `model_query` 执行。native policy 还需 serving 元数据、checkpoint 身份、embodiment 证据及现有硬件控制，不透明切换 action model。

## 证据与学习任务扩展

有限媒体 resolver 返回调用方拥有的 `AcquiredMedia`，保留精确区间、digest、脱敏来源，以及含重定向和页面在内的全部 acquisition bytes。绑定 `media_source_resolvers`、`settings`、`effect_scope`，每个 scope 注册一次并登记 undo。冲突覆盖被拒绝；撤回使待完成结果失效，不回退到其他 resolver。

每个派生 HTTP 目标遵守现有网络策略与调用方许可。站点支持不授予凭据、JavaScript/DRM 绕过、递归抓取、browser fallback、自动安装或录制/运动权限。媒体导入在多源、重试、细化和 alignment 间共享预算；历史时钟与 live view 保持独立。

任务技能声明 `metadata.leapflow.task_contract`、`path: task.json` 和精确 SHA-256。`leapflow.task.v1` 是描述性契约，不是可执行计划。激活冻结已校验 Markdown/JSON 对；声明的 companion 缺失/不匹配时拒绝，未声明的旧文档保持未评估。

`media_learning.skill_reference(task_digest, subtask_id, reference_ids, max_bytes)` 经 `TaskEvidenceReader` 解析一至四个历史 handle，需要当前冻结任务和已准入保留源。handle/digest 不提供 locator 权限、当前状态证明或模型出站许可。

敏感 artifact 私有、不同步、checksum-bound、有 TTL，并绑定 profile/workspace/session。审批与读取前后重新检查所有权、过期和 checksum。路径、URL、inline image 不能代替 artifact 权限。loopback 不证明本地处理，未知 locality 拒绝敏感证据。

私有 RECORD 准入复用类型化 normalization/privacy 边界和范围内 noise/dedup 控制，返回 receipt，不广播、不进入全局内存、不激活决策。图像保留还需单独许可与调用方 cache。取消抑制迟到引用，对不可抢占工作安排清理。

consultation 引用标记采纳、覆盖或未使用建议，不授予 permit。只有已验证节点计划确立 plan 身份。native 测量、model-assessed 条件、用户观测和未验证全任务结果分别保留。即使用量汇总到父任务，子会话仍拥有自己的证据和 consultation 权限。

## 集成限制与验证

活跃信号源由 active-source/perception 生命周期拥有，并非普遍由 `PluginFiber` 管理。健康 finding 只是建议，不隐含自动修复。scope 清理不能强制抢占 native compute、线程 I/O 或外部 server。

验证无效输入、超时、取消、发现、禁用/重启用、reload、重复 ID、重启与清理。改变共享目录时测试审批路径和两个并发 workspace。设备扩展见[硬件与技能](../hardware/)、[外设参考](../../hardware/peripheral-reference/)、[就绪参考](../../hardware/readiness-reference/)。接口一致性是必要证据，不是已测量的任务效果。
