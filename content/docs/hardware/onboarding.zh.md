---
title: 设备接入
weight: 2
---

设备经过声明、发现、准入与检查后接入。操作员确认独立于 YAML 保存，并作为准入输入。默认策略将未确认的可写通道降为只读。

{{< diagram name="leapflow-device-onboarding" wide="true" alt="声明、发现、准入、报告与受治理使用，操作员确认独立作为准入输入。" caption="发现不连接设备。准入是统一的失败关闭决策点，报告保留拒绝、降级及修复建议。" >}}

## 声明与检查

```bash
leap hw init my_sensor
leap hw validate my_sensor
leap hw list
leap hw describe my_sensor
leap hw probe my_sensor
leap hw read my_sensor CHANNEL
leap hw status my_sensor
```

`init` 生成带说明的模板，`validate` 离线检查声明，`list` 展示已准入设备。`probe` 是只读连通性检查，但会访问设备。`leap hw validate --workcells` 验证工作单元；`--devices DIR` 指定设备目录。

## 摘要绑定的确认

检查身份、单位、限值和停止行为后执行：

```bash
leap hw verify my_sensor --as OPERATOR_NAME
```

确认绑定声明摘要，修改声明会使原确认失效。`hardware.unverified_policy` 可选 `deny_write`（默认）、`prompt` 或 `allow`。确认不证明实时就绪或后续行动效果。

## 试运行

```bash
leap hw commission my_sensor
```

Commissioning 是受审批控制的首次写入，要求设备已确认。成功返回不证明物理效果，需要观察设备。

## 准入结果

| 条件 | 结果 |
|---|---|
| 无效或重复标识、缺少通道、未知版本或传输、超出设备数限制 | 拒绝 |
| 缺少停止能力或确认、可写通道无限值、图像通道可写 | 降为只读 |
| 互锁不可评估或隐私要求未满足 | 警告，并按相应操作策略拒绝 |

默认来源 `yaml,host,media` 只发现或枚举，不打开设备。发射型发现来源需显式启用。连接在使用已准入设备时延迟打开。改变声明后检查运行服务是否采用新版本。

## 采样与停止

```bash
leap hw pause my_sensor
leap hw resume my_sensor
leap hw replay SEGMENT.ndjson
leap hw estop my_sensor
```

`pause` 暂停采样，不停止设备。`replay` 用于事件诊断。`estop` 不等待审批，调用所属节点的停止路径。检查 `stop_effect` 与 `stop_verified`：请求停止不等于从反馈确认停止。保留独立的设备紧急干预手段。
