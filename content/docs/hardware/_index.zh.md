---
title: Physical AI 与硬件
weight: 4
sidebar:
  open: true
---

硬件属于同一信号空间，物理副作用则要求本地保护、声明限值与实测就绪。

{{< cards >}}
  {{< card url="protocols/" title="HCP 与 LHP" icon="link" >}}
  {{< card url="onboarding/" title="设备接入" icon="clipboard-document-check" >}}
  {{< card url="deployment/" title="主机与节点部署" icon="server-stack" >}}
  {{< card url="workcells/" title="工作单元与节点技能" icon="cube" >}}
  {{< card url="vision/" title="相机与感知" icon="camera" >}}
  {{< card url="calibration/" title="标定" icon="adjustments-vertical" >}}
  {{< card url="policies/" title="机器人策略与 Episode" icon="cpu-chip" >}}
  {{< card url="readiness/" title="就绪与互锁" icon="clipboard-document-check" >}}
  {{< card url="peripherals/" title="外设预览与控制" icon="camera" >}}
{{< /cards >}}

从只读检查开始。安装驱动、发现设备或模型产生输出均不授予执行权。保持设备有人照看，并保留独立于主机网络的物理停止手段。

## 集成契约

{{< cards >}}
  {{< card url="readiness-reference/" title="设备就绪契约" icon="shield-check" subtitle="写入检查、分类拒绝与标定证据" >}}
  {{< card url="peripheral-reference/" title="外设集成契约" icon="puzzle-piece" subtitle="Provider、传输、隐私、预览租约与所有权" >}}
{{< /cards >}}
