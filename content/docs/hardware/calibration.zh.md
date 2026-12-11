---
title: 标定
weight: 6
---

标定建立特定工作单元的变换与实测精度。部分步骤会移动机械臂；先完成设备接入，准备独立的本地干预手段。

## 连接与准备

主机与节点安装兼容 LeapFlow，完成节点声明与主模型配置。按[部署](../deployment/)准备签名公钥、连接 token 和 Fleet；私钥只留主机。

```bash
leap hw validate --workcells
leap hw verify YOUR_ARM_DEVICE_ID --as YOUR_OPERATOR_NAME
```

每个将运动的设备都需要确认。节点已运行时经 TUI 请求受治理重载，编辑 YAML 不自动生效。

## 打印与安装标定板

在安装 `vision` extra 的机器上，使用设备所属节点的工作单元 YAML：

```bash
leap hw board --workcell /absolute/path/workcell.yaml --out calibration-board.svg
```

以 **100%／实际尺寸** 打印，不能缩放适配纸张。测量标尺与方格，安装到刚性平面。腕部相机使用工作单元内静止板；固定相机的桥接要求两相机都看见静止板。若板能刚性安装在法兰上，可使用 `calib.handeye`。

## 从 TUI 标定

以下是对话请求，不是 shell 命令。使用 `hw_skill_list` 返回的完整工作单元与相机角色，每次提交一步并审阅预览。

| 步骤 | 请求内容 | 结果与运动 |
|---|---|---|
| 检查 | 列出硬件、技能、就绪及缺失标定，不运动 | 实时状态 |
| Bring-up | 运行 `calib.bringup`，先展示夹爪行程预览 | 开合夹爪并记录 |
| TCP | 用实测法兰到工具偏移运行 `calib.tcp`，`method=declared`、`offset=[X,Y,Z]` mm | TCP 变换，不运动 |
| 工作空间 | 用实测边界运行 `calib.workspace`，先预览验证 | 访问八个角点 |
| 相机 | 运行 `calib.handeye`，指定相机角色并展示完整计划 | 变换与留出验证 |
| 固定相机 | `calib.bridge` → `calib.promote` → `calib.attest` | 桥接候选，经确认从 `insufficient_accuracy` 到 `valid` |

未知数值应测量，不以名义值填补。保持板安装不变。失败后先检查机械臂状态，运动可能已经发生。

## 使用结果

仅 `valid` 坐标系可参与变换解析。检查实测精度与任务限值，再使用不运动的 `perceive.locate` 与 `grasp.propose`。若 `motion.sequence` 可用，可规划低速抓取抬升，获准后用 `hw_skill_status` 与 `arm.state` 检查。

标定不认证夹爪衬垫、抓取成功、间隙、运动学或策略。节点保留版本化 TCP、工作空间与相机记录，包括变换、内参、安装、拟合残差和验证结果。状态为 `valid`、`insufficient_accuracy` 或 `drifted`。`depends_on` 使 TCP、内参或安装变化后的依赖记录过期。

## 拒绝与修复

| 拒绝 | 后续处理 |
|---|---|
| 板尺寸不符或缺少深度 | 实测、重印，检查声明与深度对齐 |
| 姿态不可达或拟合差 | 在允许区域内改善位置、可见性与刚性 |
| 桥接身份或依赖变化 | 确认相机安装及声明，经治理重载更新 |
| 桥接证据不足 | 改善 ROI，让腕部相机正面完整观察板 |
| Attest `drifted` | 使用正面无遮挡腕部视图重新确认 |
| 未确认设备或缺少许可 | 完成确认，检查节点签发者公钥日志 |

不得放宽安全或精度限值以通过验证。

## 离线计算

`leap-calib` 仅计算，不采集、不运动、不激活：

```bash
leap-calib inspect bundle.json
leap-calib replay bundle.json --only-accepted
leap-calib estimate bundle.json --method metric_motion.v1 \
  --request request.json --output candidate.json
```

求解器使用米和弧度，硬件技能使用毫米和角度，必须检查单位边界。离线数值结果不能证明实时精度或激活坐标系，候选仍需监督标定验证。
