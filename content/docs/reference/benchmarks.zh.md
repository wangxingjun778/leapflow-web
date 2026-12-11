---
title: 评估与沙箱工作流
weight: 4
---

benchmark 衡量定义场景中的行为。LeapSpace 为桌面任务提供隔离应用环境。两者帮助在受控条件下采集证据，物理执行仍需独立 workcell qualification。

## 准备评估

定义任务、允许输入/动作、初始条件、成功指标和干预策略，记录运行时及模型配置。准备共享的结果中不含敏感内容。

```bash
python -m pip install 'leapflow[benchmark]'
leap-bench --help
leap-bench list
leap-bench doctor
```

具体场景可能依赖数据、模型服务或设备环境，先检查帮助。

| 命令 | 用途 |
|---|---|
| `list` | 发现场景与 adapter |
| `doctor` | 检查环境 |
| `run` | 执行所选场景 |
| `resume` | 继续中断评估 |
| `report` | 汇总保存结果 |
| `gate` | 与就绪指标比较 |

gate 未通过也是评估结果。保留测量，区分缺依赖、不完整尝试与任务失败。

## 解释证据

报告评估领域与指标。可用时分别记录完成度、干预率、副作用、延迟与模型成本。重复试验、改变条件，再讨论可靠性与迁移。

结果只描述已测试配置，不自动调优、不授予动作权限、不证明其他环境就绪。

## LeapSpace

```bash
python -m pip install 'leapflow[leapspace]'
```

可选 CUA sandbox 依赖要求 Python 3.11–3.13。检查可用应用与任务权限。沙箱观测进入同一准入与决策边界，隔离不授予无关主机资源权限。

## 物理资格验证

policy 输出、节点技能成功与 benchmark 结果分别回答不同问题。serving 兼容性、部署行为和 embodiment 需独立验证。运动前确认 commissioning、标定、当前观测与适用同意。

见[机器人策略](../../hardware/policies/)和[验证与变更管理](../development/)。
