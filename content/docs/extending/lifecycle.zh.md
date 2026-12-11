---
title: 生命周期与信任
weight: 2
---

启用状态、运行实例和可靠性历史分别回答能力是否暴露、当前实例是否运行，以及哪些证据支持其行为。完整状态与治理表见[插件生命周期规范](../plugin-lifecycle/)。

## 运行生命周期

```text
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
              ↓
            FAILED → LOADING

PENDING → DRAFT → ACTIVE  (isolated candidate promotion)
```

有依赖实例等待 provider，隔离 `DRAFT` 候选在提升前不发布 live handler。禁用或卸载移除工具并释放资源。reload 替换运行实例，当前回合保留原 handler 快照，但已释放资源仍可能影响调用。

`EffectScope` 先释放子 scope，再按逆序释放任务、订阅、客户端与动态注册；重复释放幂等，单项失败不终止其余清理。同步 reload 可安排异步清理，不能强制排空不可抢占工作。

## 渐进信任

| 等级 | 默认提升证据 |
|---|---|
| `DRAFT` | 新建或未经证明 |
| `CANDIDATE` | 连续 5 次成功 |
| `VERIFIED` | 连续 20 次成功 |
| `PRODUCTION` | 连续 50 次成功 |

连续 3 次失败导致降级。内部缺陷冻结信任，只有显式 reset 才恢复 `DRAFT` 并清空计数。成功、普通 reload、重新启用均不解冻。信任在 profile 中按插件保留，禁用不删除历史。

技能成熟度、硬件通道信任、运行 fiber 与插件信任独立。高信任插件仍可能请求不可逆操作，物理技能也可能每次执行都需同意。

## 检查与管理

```text
/plugin
/plugin status PLUGIN_ID
/plugin plan PLUGIN_ID
```

变更前检查当前帮助、精确 artifact、依赖、活跃任务及其他客户端。管理变更需相应 daemon 路径和高风险审批，不签发永久 grant。合格 `PRODUCTION` reload 的窄豁免不覆盖安装、rollback、禁用、启用或移除。生成、校验与安装是独立结果，不把生成请求当作改变后源码的执行许可。

`plugin_list` 提供 live capability report；`plugin_status` 显示工具、依赖、fiber/generation、信任、用量和建议。安装文档或源码不能证明运行时可用。

## 三个独立状态轴

| 状态轴 | 问题 | 示例 |
|---|---|---|
| Runtime fiber | 实例是否加载并发布 handler？ | `PENDING`、`LOADING`、`ACTIVE`、`FAILED`、`DISPOSED` |
| Progressive trust | 累积了什么可靠性证据？ | `DRAFT` 至 `PRODUCTION`，冻结 |
| Operational configuration | 是否准入已安装能力？ | 启用、禁用、移除 |

`DRAFT` fiber 与 `DRAFT` trust 不是同一状态。可信历史可以保留在禁用插件上，活跃实例也可以尚未证明可靠。

## 操作流程

首次安装审阅 manifest、签名/digest、需求与兼容性，完成结构和隔离校验，批准精确变更，再检查 live 状态并运行有界只读用例。工具返回成功与实际任务效果分别验证。

reload/rollback 前检查版本、消费者和物理资源。协调所有受影响客户端，变更后检查 generation 与依赖。不能覆盖文件后推断 daemon 已更新；在途失败须保留副作用证据。

错误率升高时检查分类失败、信任、耗时和 audit。健康 finding 和 quarantine 建议不自动禁用。需要干预时经管理路径禁用/移除，重复前核实效果。`plugin_remove(plugin_id, delete_source=True)` 清理 live 实例与源码，底层文件 uninstall 不释放实例。

重复 ID 被拒绝，不替换现有插件。替换使用管理 reload/rollback，不依赖 marketplace 版本标签。

## 重启与共享范围

| 状态 | 重启后 |
|---|---|
| profile 文件和禁用设置 | 保留，重新发现时尊重 |
| 信任、计数、冻结 | 经持久化保留 |
| 运行 fiber | 重新创建 |
| 滚动使用样本 | 内存窗口重置 |

统计含调用、成功/失败、平均/P95 耗时和近期错误率，默认每工具窗口 500。超时并非通用资源配额或限流，汇总统计也不是长期逐调用历史。

多个不同 workspace 的 TUI 共享 daemon/profile 的目录变更和信任积累，但会话、历史、上下文、artifact、审批与取消保持独立。目录管理要考虑全部客户端，并验证两个并发 workspace 的身份、结果和用量。

## 需求驱动披露与前缀稳定性

注册先提供发现，精确 schema 随任务需要激活。`tool_search`、`tool_describe` 在当前调用方目录解析；未加载能力返回可恢复不可用信息。激活不绕过审批或信任。

稳定前缀保留系统文本、schema 和冻结摘要的字节一致性，历史检索、研究笔记和 specialist 结果置于前缀之外。目录变更只影响未来组装。

## 任务引用与 specialist 生命周期

历史 handle 需要当前冻结任务、选定子任务、精确修订/digest 和调用方保留源。scope 释放取消读取、清理 cache，不将历史证据当作当前场景，也不授予出站许可。

specialist handle 固定服务/provider/codec/contract 修订。普通启用编辑影响后续准入；禁用/移除不可逆撤销旧 handle 并抑制迟到结果，重新启用只获取新 handle。关闭最后 handle 释放拥有的 client；取消不能强停外部 server 或 native compute。保存配置与有效发布分别报告。

consultation 引用解释建议来源，不授予 permit。子会话拥有自己的证据，即使推理成本汇总到父任务。物理执行仍检查许可、lease、freshness、标定和 workcell 同意。见[模型](../../guide/models/)与[相机与感知](../../hardware/vision/)。

## 验证边界

测试无效输入、超时、取消、禁用/启用、reload、移除、重启、重复身份和实际审批路径。自动清理、配额、健康修复或统一生命周期只能在对应扩展已接通并验证时声明。真实 serving、部署、embodiment 与运动需独立授权验证；参见[审批与恢复](../../architecture/safety/)和[验证与变更管理](../../reference/development/)。
