---
title: 运动前观察工作单元
weight: 3
---

目标是检查设备声明、连通性与观测新鲜度，不写执行器、不进行 commissioning。

## 前提

host/node 已接入，工作单元已有设备声明，敏感相机观测得到授权。示例标识和通道名需替换为真实声明值。

## 离线声明检查

```bash
leap hw validate path/to/device.yaml
leap hw validate --workcells
```

`validate` 不连接设备。先处理未知字段、缺少角色和声明不匹配。

```bash
leap hw list --json
leap hw describe arm_1
```

确认设备、通道、单位和操作边界。缺设备时调查准入和连通性，不直接推断硬件不存在。

## 连接与健康

```bash
leap hw probe arm_1
leap hw status --json
leap hw read arm_1 joint.j1.position
```

`probe`、`read` 不需写模式或 permit。数据过期时检查采样是否运行；`pause`/`resume` 控制采样，不控制设备。

## 查看工作单元

```bash
leap board
```

TUI `/board devices` 列设备，`/board device DEVICE_ID` 打开视图，`/board rescan` 重新发现。相机预览是独立敏感观测，遵守同意与 lease。

| 检查 | 解读 |
|---|---|
| 声明已确认 | 检查 operator 与 digest；verification 和 commissioning 分离 |
| 写模式 | 节点为 `permit_required`、`observe_only` 或显式 `trusted_v1` |
| Permit issuer | 默认模式中节点信任 host 签名公钥 |
| 就绪 | 检查声明前提和当前观测 |
| 坐标系/标定 | 所选技能所需 frame 有效且准确度足够 |

## 请求观察，而非运动

选择声明只读效果的已安装技能，例如条件满足时的 `perceive.snapshot`、`perceive.locate`。只读执行仍遵守 lease、freshness 和 capture 同意。

结果应含时间及适用的有效 frame 坐标，缺证据明确报告，不由历史图像推断当前场景。运动计划是另一请求，需要相应审阅与执行权限。

## 结束

成功观测只建立连通性和当前证据，不证明所有任务物理就绪，不 commissioning、不认证抓取、不授权运动。关闭临时预览，恢复诊断修改的采样配置。

后续运动前了解干预路径：`leap hw estop DEVICE_ID` 无审批执行 halt，`leap hw stop` 关闭本地节点。二者均不等于已验证断电，见[节点关闭](../../hardware/deployment/)。
