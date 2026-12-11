---
title: 设备就绪契约
weight: 10
description: 声明前提、分类拒绝、标定证据与执行边界。
---

操作员确认声明、设备当前就绪、坐标系满足实测精度与行动获准是四个不同事实。通道示例参见[就绪与互锁](../readiness/)，监督流程参见[标定](../calibration/)。

{{< diagram name="leapflow-write-gate" wide="true" alt="通道声明条件、行动同意与节点执行控制是物理写入前的不同阶段。" caption="可行性先于同意。获准行动仍受节点本地执行条件约束。" >}}

## 写入契约

| 阶段 | 所需事实 | 失败结果 |
|---|---|---|
| 解析 | 设备与通道存在 | 具体解析失败 |
| 分类 | 可写方向与匹配效果 | 拒绝不兼容操作 |
| 描述 | 配置要求时已有描述 | 请求缺少描述 |
| 限值 | 数值与速率符合 envelope | 拒绝不可行请求 |
| 就绪 | 可达与可读互锁满足 | 审批前返回修复 |
| 同意 | 行动描述与适用 grant | 拒绝或请求策略支持的选择 |
| 执行 | 写入模式、许可、本地条件 | 保留真实副作用状态 |

`requires_interlocks` 引用设备的 `interlocks`，支持 `eq`、`ne`、`lt`、`le`、`gt`、`ge`，默认 `eq` 与 `true`。缺失、不可读、读取失败均不满足。`declared: false` 区分缺少声明与实测 false。初始化与回零属于驱动；模型判断不能替代读数。HCP 不实现厂商状态机或过程执行器。

## 拒绝

返回 `not_ready`、`device_not_ready`、`blocks_approval: true` 与 `side_effect_state: none`。人类说明与 `repair.unmet` 指向相同源通道、比较和值。`retryable: true` 仅表示恢复前提后相同请求可能可行，不授权立即重试或放宽条件。无法满足声明条件时不请求审批。

## 声明确认

```bash
leap hw verify DEVICE_ID --as OPERATOR_NAME
```

YAML 外记录操作员、规范声明摘要与时间。旧 verifier 字符串、缺少摘要或已修改声明均不确认当前版本。默认将未确认通道降为只读，其写入失败为 `channel_not_writable`。确认不证明标定或就绪，也不消除 halt、限值、互锁和审批。当前模板用 `leap hw init`；实用指南中的旧 `hc.v0` 示例仅解释语义。

## 预览与不可逆输出

`dry_run: true` 检查并报告操作，不请求行动审批、不写执行器，但可能读取或 probe。失败可报告 `interlocks_unsatisfied`，成功不授予执行权、不预留未来状态。Dispense 即使声明可逆仍作为不可逆输出，每次单独确认，不复用会话或配置档案同意。

## 精度与稳定

正 `tolerance` 按绝对精度归一化，不按限值区间。示例 0.5 °C 容差下，0.3 °C 偏差为 0.6，不是概率。`first_order` 等待为 `max(settling_time_s, 5 × settling_tau_s)`；此前不按稳定结果评分。默认 `step`、零时间常数。真实参数来自声明与实测。

## 标定记录

版本记录保留变换、内参、安装、参数、残差、验证和依赖。存储负责历史，驱动与标定方法负责算法、单位。不要直接打开运行时数据库作为操作捷径。

| 状态 | 解释 |
|---|---|
| `valid` | 在已测条件下可解析变换 |
| `insufficient_accuracy` | 有结果但精度不足或未建立 |
| `drifted` | 条件变化使原资格失效 |

TCP、内参或安装被替换时，相关记录与计划过期。小拟合残差不证明绝对精度。

## 监督标定

1. 声明相机角色、父坐标系、实测板尺寸与保守实测 `bootstrap_box`。
2. 用 `leap hw board --workcell /path/to/workcell.yaml --out calibration-board.svg` 导出。需要 vision，不打开设备、不覆盖已有文件。
3. 按 100% 打印，测量标尺与方格，刚性平面安装。
4. 检查就绪，逐个审阅 `calib.bringup`、`calib.tcp`、`calib.workspace`、`calib.handeye`。物理运行保留正常预览与审批。
5. 拟合和留出验证期间保持安装不变，`calib.verify` 检查有效版本。

固定相机静止板路径通过 `calib.bridge` 拟合，`calib.promote` 先安装为 `insufficient_accuracy`，再以有效腕部参考 `calib.attest`。无板且运动的 `calib.screws` 也是候选路径，不是精度证书，仍需确认。

留出界限需包含声明的系统误差，不重复计算。腕部可见性、长杠杆、身份变化与过期标定可能主导结果，应改善证据而非扩大允许误差。

| 拒绝 | 修复 |
|---|---|
| 尺度不符或缺少深度 | 测量、重印、检查对齐与内参 |
| 可达姿态不足 | 在声明范围内调整位置，规划保持有界 |
| 所有者或依赖变化 | 确认安装，经治理更新声明 |
| 精度不足 | 重测或用合格参考确认 |
| 依赖过期 | 恢复变化组件及其依赖 |

`calibration.max_target_scale_error`、`min_ring_scale`、`ring_attempts` 限定行为，不允许盲目物理重试或降低资格要求。分别报告实测精度与任务限值，参见[能力与限制](../../reference/implementation-status/)。
