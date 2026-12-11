---
title: 术语表
weight: 6
---

相关概念按职责分组，区分证据、权限与运行状态。

## 观测与推理

| 术语 | 含义 |
|---|---|
| Signal（信号） | 带来源、时间和范围的类型化观测，准入后才能影响决策 |
| OODA | Observe、Orient、Decide、Act，当前任务的执行循环 |
| PCD（渐进式上下文披露） | 在模型预算内选择所需指令、工具与证据 |
| Working memory（工作记忆） | 受 token 和检索边界约束的任务相关保留信息 |
| Stable prefix（稳定前缀） | 可通过 provider 缓存复用的兼容 prompt 内容 |
| Volatile context（动态上下文） | 随回合变化的观测与检索信息 |
| Freshness（新鲜度） | 观测是否足够新，适合当前操作 |
| Evidence scope（证据范围） | 保留观测关联的 profile、workspace、session、资源和同意 |

## 学习与适应

| 术语 | 含义 |
|---|---|
| Learn & Evolve | 示范学习、执行反馈和受治理能力演化 |
| Demonstration learning（示范学习） | 从有范围的实时实践或媒体提取有证据支持的流程 |
| Skill（技能） | 带目标、条件、步骤、证据与成熟度的可复用流程 |
| Draft（草稿） | 保留不确定性的可审阅候选，创建不授权执行 |
| Task artifact（任务产物） | 与 `SKILL.md` 关联的 `task.json`，描述意图、子任务、条件和证据 |
| Episode（尝试记录） | 一次尝试的可用观测、动作与结果 |
| Retrospective teacher（回顾评估模型） | 基于保留尝试给出判断与改进建议 |
| Revision proposal（修订提案） | 绑定目标文档版本的可审阅贡献 |
| Capability requirement（能力需求） | 经验证任务所需操作与相关约束 |
| Live resolution（实时解析） | 获取能力前检查当前目录是否满足需求 |
| Causal record（因果记录） | 证据、决策、实际变更与后续效果的关联 |
| No-op（无变更） | 不需要新流程或能力变化的明确结果 |
| Validation levels（验证层次） | 接口一致性、声明适用性、实际效果分别报告 |
| Physical RSI | 通过重复实践改善物理任务行为的研究目标，进展需要实证评价 |

## 治理与生命周期

| 术语 | 含义 |
|---|---|
| Approval（审批） | 针对具体动作、范围、参数与限制的同意 |
| Side effect（副作用） | 动作引起的文件、服务、消息或物理状态变化 |
| Uncertain effect（不确定效果） | 反馈失败/缺失时动作仍可能完成，重放前需核实 |
| Recovery（恢复） | 根据失败分类和已知效果采取有界响应 |
| Plugin（插件） | 通过发现和生命周期提供声明能力的扩展 |
| Operational lifecycle（运行生命周期） | 实例加载、活跃、失败、卸载和释放 |
| Progressive trust（渐进信任） | 按插件记录 `DRAFT`、`CANDIDATE`、`VERIFIED`、`PRODUCTION` |
| Frozen trust（冻结信任） | 内部缺陷状态，需显式 reset 和重新积累证据 |
| Demand-driven admission（需求驱动准入） | 随任务需要披露与激活精确工具 schema |

## 硬件

| 术语 | 含义 |
|---|---|
| HCP | Hardware Context Protocol：设备声明和六方法操作接口 |
| LHP | LeapFlow Hardware Protocol：host/node 发现、路由、有界观测和状态 |
| Device declaration（设备声明） | 人工编写的通道、单位、操作边界、互锁与 transport 设置 |
| Workcell（工作单元） | 定义物理任务的设备、角色、坐标系与策略 |
| Node skill（节点技能） | 在设备拥有节点计划和执行的流程 |
| Plan digest（计划摘要） | 将审批绑定精确执行计划的 hash |
| Permit（执行许可） | 带范围和过期限制的签名一次性授权，默认写模式要求 |
| Lease/deadman（租约与失联保护） | 无所需 heartbeat 时过期的节点本地所有权 |
| Write mode（写模式） | `permit_required`、`observe_only` 或显式选择的 `trusted_v1` |
| Commissioning（投运） | 对已验证设备进行受控、获批首次写入 |
| Calibration（标定） | 物理操作所需的实测关系和操作区域 |
| Hardware-channel trust（通道信任） | 按设备通道记录的可靠性与策略，不等于插件信任 |

## 用户入口

| 术语 | 含义 |
|---|---|
| Profile | 指定用户范围的配置、凭据、存储与运行资源 |
| Workspace（工作区） | 任务关联的项目或资源边界 |
| Session（会话） | 绑定原始 workspace 的对话身份 |
| `leapd` | 多个隔离客户端共享的 profile-owned daemon |
| LeapBoard | 会话分析、观测健康和设备检查界面 |
| Gateway | 平台认证与共同治理下的对话集成 |
| Specialist（专用模型） | 独立 serving，提供有界只读建议或感知 |
| LeapSpace | 用于任务评价的可选沙箱应用环境 |
