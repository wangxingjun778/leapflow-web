---
title: "插件生命周期规范"
weight: 6
description: "独立的运行、信任和配置状态，以及受治理变更、重启和撤销行为。"
---

生命周期需要解释能力是否可用，以及哪些证据支持继续使用。运行实例、可靠性历史与启用配置具有独立含义。本文补充[生命周期与信任](../lifecycle/)和[开发契约](../plugin-development/)。

## 三个状态轴

| 状态轴 | 状态 | 含义 |
|---|---|---|
| Runtime fiber | `PENDING`、`DRAFT`、`LOADING`、`ACTIVE`、`FAILED`、`UNLOADING`、`DISPOSED` | 一个运行实例的生命周期 |
| Trust | `DRAFT`、`CANDIDATE`、`VERIFIED`、`PRODUCTION`；冻结标志 | 每个插件累积的可靠性证据 |
| Operational configuration | 启用、禁用、移除 | 是否准入已安装能力 |

活跃插件可以仍为 draft trust；production-trust 插件可以被禁用。`DRAFT` fiber 指隔离候选，并非仅仅信任标签。

### 运行迁移

```text
PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED
              ↓
            FAILED → LOADING

PENDING → DRAFT → ACTIVE  (validated candidate promotion)
```

无依赖插件可直接激活，有依赖插件等待 provider。加载失败保持可观测，只通过所属生命周期重试。draft 候选在原子提升前不发布 live handler。

新实例获得 generation 身份。reload 释放旧 fiber、替换实例、发布新目录，使未来组装失效。当前回合保留 handler 快照，但不继续拥有已释放资源；其他客户端 reload provider 时，异步调用仍可能失败。

### 资源释放

`EffectScope` 拥有注册、订阅、任务、客户端和子 scope。先处理子 scope，再按登记逆序释放效果；重复释放幂等，单项失败不阻止其余清理。动态 interceptor/codec/factory 注册需显式 undo。

同步 reload 可调度异步清理，不同步排空 native 或线程工作。取消抑制迟到结果，但不能强停外部 server，也不能证明待完成外部效果未发生。

## 渐进信任

| 等级 | 默认证据 |
|---|---|
| `DRAFT` | 新建或尚未证明可靠的插件 |
| `CANDIDATE` | 连续 5 次成功 |
| `VERIFIED` | 连续 20 次成功 |
| `PRODUCTION` | 连续 50 次成功 |

连续 3 次失败导致降级。内部缺陷冻结信任，直到显式 reset 将其恢复 `DRAFT` 并清空计数。成功调用、重新启用或普通 reload 不解冻。禁用不抹除信任历史。

信任跟随插件记录，不形成 workspace 独立目录。它不证明所有输入下正确、物理结果成功或任意操作已获许可。技能成熟度、技能演化、硬件通道信任与 fiber 生命周期分别管理。

## 治理矩阵

| 操作 | 治理边界 | 应检查的结果 |
|---|---|---|
| List/status/versions | 只读检查 | live 工具、generation、信任、依赖、用量 |
| Install | 适用的高风险管理审批与校验 | 精确 artifact、分阶段检查、发布、draft trust |
| Reload | 管理审批；合格 `PRODUCTION` 插件有窄范围豁免 | 新 generation 和未来目录 |
| Rollback | 受治理的版本替换 | 选定 artifact 与活跃版本 |
| Disable | 受治理管理变更 | 移除准入与资源清理 |
| Enable | 受治理管理变更 | source/依赖可用，信任不变 |
| Remove | live 释放，可选源码删除 | unregister、reload 元数据清理、文件结果 |
| Generate | 启用的生成服务和适用工作流策略 | 生成、校验、暂存或安装结果 |
| Trust reset | 显式支持的管理干预 | draft 观察期及清空冻结/计数 |

管理变更不签发永久 grant，缺失必要审批时拒绝。reload 豁免不覆盖其他变更。主动生成行为以安装版本帮助为准；生成与安装是独立决定，改变后的源码不能复用精确 artifact 的许可。

`plugin_remove(plugin_id, delete_source=True)` 同时处理 live 移除与源码删除。marketplace 文件卸载不能释放运行实例。self-management 能力拒绝自我禁用。

## 发现与披露

工具插件通过内置包、profile 文件、marketplace 和显式注册发布，没有 `ToolPlugin` setuptools entry-point 组。其他类别使用各自注册表/发现组，生命周期所有者也可能不同。

`agent.admission_policy: demand_driven` 在精确 schema 可调用前暴露紧凑发现信息。激活在当前回合快照中解析名字；技能依赖、校验后的当前计划和该会话已用精确工具可提供披露，不隐式保留整个分类。激活不授予审批或信任豁免。

已承诺 prompt 前缀保留稳定系统文本、schema 和冻结摘要。检索证据及 specialist 结果位于前缀之外。目录变更影响未来组装，不重写当前回合的已承诺内容。

## 操作流程

### 首次安装

1. 审阅身份、source digest/签名、需求、兼容性和依赖。
2. 校验结构、导入、Protocol 一致性和有界隔离行为。
3. 经正常路径批准精确管理变更。
4. 检查 live capability report、fiber/generation 和 draft trust。
5. 先运行有界只读用例，再独立核实受监督操作的效果。

安装成功只建立候选接口，不认证设备就绪或任务有效性。

### Reload 或 rollback

检查版本和所有活跃使用方，协调客户端，释放资源前使物理使用方停止工作。执行管理操作后检查 generation、启用状态和依赖，再运行有界兼容性用例。覆盖源码文件不证明 daemon 已更新。

在途操作失败时，恢复前保留副作用状态。旧 handler 引用不授予重复执行不确定变更的许可。

### 故障或安全事件

检查分类失败、信任迁移、耗时和脱敏 audit。健康 finding 和 quarantine 建议不等于自动禁用。需要干预时经治理 surface 禁用/移除；重复前核实外部效果。

修复与显式 reset 独立。重新启用不恢复冻结代码的信任。不将直接修改持久化行作为常规公共恢复流程。

### 重复身份

注册拒绝冲突，不替换现有插件。检查目标版本，通过受管理 reload/rollback 替换。marketplace 版本字符串不建立 live 版本身份。

## 持久化与共享范围

| 状态 | 重启行为 |
|---|---|
| profile 源码与禁用配置 | 保留，重新发现时尊重 |
| 信任、连续计数、冻结状态 | 经 profile 持久化保留 |
| fiber 对象与代际资源 | 重新创建 |
| 每工具滚动使用样本 | 内存窗口重新开始 |

用量摘要含次数、成功/失败、平均/P95 耗时和近期错误率，默认每工具 500 个样本。有界工具/sandbox 超时不是通用 CPU/内存配额、限流或长期逐调用历史。

不同 workspace 的 TUI 共享 profile 目录变更与信任积累，保留独立对话身份、历史、上下文、artifact、审批、取消和子任务所有权。改变共享目录时验证并发客户端；聚合报告必须注明范围。

## Specialist 服务生命周期

specialist 声明仅在 profile。持久配置保存与有效运行时发布分别报告。空目录时配置管理仍可用，不隐含新增 watcher 或执行循环。

handle 固定服务、provider、codec、task-contract 修订。普通启用编辑影响后续准入；禁用/移除 ID 不可逆地撤销此前 handle 并抑制迟到结果。重新启用只准入新 handle，不复活旧 handle。provider/codec/contract 撤回同样使调用失效，不静默替换语义。

最后一个 handle 释放时关闭其 provider/client，shutdown 清理其余资源。取消不停止远端 serving，也不强制抢占 native compute。物理模型使用不隐含队列或透明 action-model failover。

有界检查、locality、egress、撤销见[模型与只读 specialist](../../guide/models/)。

## 历史引用与物理执行

任务 handle 需要当前冻结任务、精确修订/digest、一个选定子任务及调用方保留源。释放时取消读取并清理 cache。历史证据不证明当前条件，也不授予网络披露。

consultation 记录解释建议来源，不授予权限。子证据保持子会话所有权。物理执行独立检查 workcell 同意、标定、新鲜度、设备边界、lease、write mode 和适用 permit。受控停止或完成 native run 不等于全任务成功。

## 执行边界

| 机制 | 支持的边界 | 不隐含 |
|---|---|---|
| 每回合快照 | 已选 handler 身份稳定 | 资源持续可用或调用完成 |
| EffectScope | 所有权清理与迟到结果抑制 | 所有工作的强制抢占 |
| Sandbox | 适用子进程隔离与超时 | 通用资源/安全认证 |
| 健康 finding | 可检查建议 | 自动修复 |
| 渐进信任 | 可靠性历史与窄策略豁免 | 任意操作或物理许可 |
| 其他 Protocol | 可发现扩展契约 | 普遍 fiber-managed reload |

活跃信号源使用 active-source/perception 生命周期；gateway/provider 应说明自身 reload 所有权。验证超时、取消、禁用/启用、移除、重启、重复 ID、审批及两个并发 workspace。serving 部署、embodiment qualification 与真实运动需要独立授权验证。
