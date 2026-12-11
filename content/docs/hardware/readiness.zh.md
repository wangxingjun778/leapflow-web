---
title: 就绪与互锁声明
weight: 8
---

可写通道可能要求设备完成回零、初始化或标定。HCP 通过 `Envelope.requires_interlocks` 与可读 `Interlock` 比较声明这些前提；驱动或 app pack 实现达到该状态的过程。

就绪、声明确认、停止能力与实测标定精度相互独立。先完成[设备接入](../onboarding/)，监督标定参见[标定](../calibration/)，完整约束参见[就绪契约](../readiness-reference/)。

{{< diagram name="leapflow-write-gate" wide="true" alt="写入先检查通道、声明限值与互锁，再经过同意、许可及节点本地执行条件。" caption="可行性先于同意。未满足的声明前提应返回具体修复，不先消耗用户审批。" >}}

## 前提与拒绝

互锁指定源通道、操作符和值，可写通道列出所需互锁 ID。支持 `eq`、`ne`、`lt`、`le`、`gt`、`ge`，默认 `eq` 和 `true`。驱动报告实测状态，不能因过程已请求或模型判断成功而写入 ready。

`hw_actuate`、`hw_configure`、`hw_dispense` 在审批前检查设备、可写性、效果类型、必要描述、限值、速率、连通性与互锁。缺少声明、不可读或读取失败均不满足；缺少互锁标记 `declared: false`，区分声明修复与初始化。

```json
{
  "ok": false,
  "failure_code": "not_ready",
  "failure_class": "device_not_ready",
  "blocks_approval": true,
  "retryable": true,
  "recoverability": "ready_state_required",
  "side_effect_state": "none",
  "repair": {
    "kind": "device_readiness",
    "device_id": "robot_arm_r1",
    "channel_id": "joint_shoulder",
    "unmet": [{
      "interlock_id": "homed",
      "channel_id": "homed_state",
      "operator": "eq",
      "value": true,
      "declared": true
    }]
  }
}
```

该缩略结果未包含完整人类说明。`retryable` 表示恢复就绪后相同请求可能可行，不是要求持续重试；此拒绝没有写入。

## 确认不等于就绪

`leap hw verify DEVICE_ID --as OPERATOR_NAME` 在 YAML 外保存摘要绑定的操作员确认。默认策略使未确认通道只读，其写入错误为 `channel_not_writable`，不是 `not_ready`。YAML 的 `verified_by` 不替代此流程；声明修改后需要重新确认。确认不消除停止能力或其他准入条件。

## Dry run

`dry_run: true` 执行可行性检查但不请求行动审批、不写执行器；可能读取或 probe 设备，因此不是零设备 I/O。预览可返回 `interlocks_unsatisfied` 与具体失败列表。成功预览不授予同意、不保留未来物理状态。

Dispense 即使声明可逆也作为不可逆输出处理，每次单独确认，不复用会话或配置档案级同意。

## 声明示例

以下是用于解释的旧 `hc.v0` 字段片段，非可运行厂商驱动。当前模板使用 `leap hw init`。`python` 传输的外部工厂须在所属节点安装验证。所有数值仅为示例，不是硬件实测限值。

### 回零

```yaml
channels:
  - channel_id: homed_state
    direction: read
    quantity: homing_state
    effect: read
  - channel_id: joint_shoulder
    direction: readwrite
    quantity: angle
    unit: deg
    effect: actuate
    verify_after_write: true
    envelope:
      declared: true
      min_value: -170.0
      max_value: 170.0
      max_rate: 45.0
      quantization: 0.01
      settling_time_s: 0.5
      reversible: true
      requires_interlocks: [homed]
interlocks:
  - interlock_id: homed
    channel_id: homed_state
    operator: eq
    value: true
```

其他准入条件满足后，`homed_state: false` 仍阻止运动；新鲜 true 读数仅允许进入正常审批，不自动执行。

### 相机标定

可读 `calibrated` 与 `requires_interlocks: [calibrated]` 表达标定前提。未确认、缺少 halt 的旧示例默认只读；确认本身不能消除全部降级。不要为了准入改写停止能力。

### 容差与稳定时间

```yaml
envelope:
  declared: true
  min_value: 4.0
  max_value: 85.0
  max_rate: 5.0
  quantization: 0.1
  tolerance: 0.5
  settling_model: first_order
  settling_tau_s: 2.0
  settling_time_s: 3.0
  reversible: true
  requires_interlocks: [pid_ready]
```

`tolerance` 是绝对精度。示例 0.3 °C 偏差归一化为 `0.3 / 0.5 = 0.6`，不按宽限值区间缩小。稳定等待为 `max(settling_time_s, 5 × settling_tau_s)`，示例为 10 秒，之前的观察不按稳定结果评分。默认模型为 `step`、时间常数为零。真实参数来自声明与测量。

## 驱动与标定边界

回零命令、矩阵、算法、收敛与厂商配置属于驱动或 app pack。HCP 只表达中立前提与分类拒绝。技能层保留版本化变换、依赖与实测精度。监督流程为 `calib.bringup` → `calib.tcp` → `calib.workspace` → `calib.handeye`；固定相机另经桥接、提升与确认。数值拟合不证明计量精度。
