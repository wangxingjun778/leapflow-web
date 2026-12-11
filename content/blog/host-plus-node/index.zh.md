---
title: 'Host 与 node：分离推理和本地硬件控制'
summary: '任务规划、节点技能与设备控制如何保持独立的时序和权限边界。'
date: '2026-11-12'
authors: [LeapFlow 团队]
categories: [物理智能]
tags: [hardware, lhp, hcp, deployment, robotics]
diagram: leapflow-hardware-stack
cover:
  alt: '设备声明、HCP 接口和多节点 LHP 网络'
---

物理控制与模型规划处在不同时间尺度。host 休眠、模型停滞或网络中断时，设备仍需要有界命令、当前状态和本地干预。LeapFlow 的 host-plus-node 部署分离这些职责。

## 部署模式

| 模式 | 描述 |
|---|---|
| Host only | 边缘节点不运行 LeapFlow |
| Host + node | host agent 与边缘 `leap hw serve`，远端设备推荐 |
| Node only | 边缘节点独立运行 |

按设备所有权和所需自主性选择。host-plus-node 将计划、上下文与审批留在 host，设备访问和节点技能放在硬件附近。

{{< diagram name="hardware" wide="true" alt="host 通过 LHP 连接各自拥有设备的节点，设备经 HCP 声明和操作" caption="声明、节点网络与设备访问的职责。图示不构成跨设备实时频率或成功执行保证。" >}}

## 分离的理由

模型调用可以等待、重试或取消，本地控制仍有边界。节点停止不等待 host 推理回合。认证、freshness、lease 和网络故障成为明确部署检查。

## 节点设置

两侧使用兼容版本。新安装先准备 profile 与日志目录，配置 host 的 permit issuer 公钥及受保护连接 token；既有部署复用密钥和 token。

```bash
# Node: the host private signing key remains on the host.
export LEAPFLOW_LHP_PERMIT_ISSUER_KEYS="$HOME/host-permit.pub.pem"
# Generate a connection token only for a new installation.
openssl rand -hex 24 > ~/.leapflow/.lhp-token && chmod 600 ~/.leapflow/.lhp-token
LEAPFLOW_LHP_TOKEN="$(cat ~/.leapflow/.lhp-token)" \
  leap hw serve --node-id edge01 --host 0.0.0.0 --port 8767 \
    --log-file ~/.leapflow/logs/lhp-node.log
```

`serve` 前台运行，其他机器可达时需 token。`leap hw stop` 关闭本地节点，不认证断电或保留物理状态。完整步骤及 shutdown 边界见[部署](../../docs/hardware/deployment/)。

## 从任务到设备操作

LHP 承担 host/node 的发现、有界请求与状态。连接认证、执行 permit 与节点 lease 各有目的。host 在 live 目录解析能力，不把声明当成可用性证明。

HCP 包含声明部分——通道、单位、操作范围、互锁和来源，以及六方法 `open`、`close`、`read`、`write`、`probe`、`halt`。共同接口支持跨设备类型发现和治理，技能迁移仍需兼容能力、标定与当前条件。

南向适配器连接 ROS 2、Piper、Feetech、RealSense、模型服务与 MCP 等接口，vendor 访问留在设备拥有进程。

## 计划绑定审批

`permit_required` 下，批准计划获得带范围、过期和单次使用限制的签名 permit。节点验证 permit 与独立计算的 plan digest，再执行本地检查。紧急 halt 不依赖 planner 审批。其他 write mode 具有不同含义，需明确审阅。

技能 run 成功只报告自身结果。当前观测和任务专用检查仍用于建立实际物理效果。

继续阅读[HCP 与 LHP](../../docs/hardware/protocols/)和[工作单元](../../docs/hardware/workcells/)。
