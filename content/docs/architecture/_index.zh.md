---
title: 系统架构
weight: 3
sidebar:
  open: true
---

架构围绕一个问题组织：观察证据如何成为有用且受约束的行动？

{{< cards >}}
  {{< card url="overview/" title="系统概览" icon="squares-2x2" >}}
  {{< card url="signals/" title="信号边界" icon="signal" >}}
  {{< card url="context/" title="上下文、记忆与缓存" icon="rectangle-stack" >}}
  {{< card url="ooda/" title="OODA 与执行深度" icon="arrow-path" >}}
  {{< card url="safety/" title="审批与恢复" icon="shield-check" >}}
  {{< card url="evolution/" title="学习与演化" icon="sparkles" >}}
{{< /cards >}}

先阅读概览，再沿观察、上下文、决策与执行理解责任边界。学习和演化是独立反馈流程。图示表达职责，不是通用事件时序或实测控制频率。

## 设计讨论

{{< cards >}}
  {{< card url="ooda-framework/" title="自适应学习循环" icon="arrow-path" subtitle="获取、执行、演化与上下文学习" >}}
  {{< card url="adaptive-depth/" title="自适应深度执行" icon="rectangle-stack" subtitle="有界帧、持久定向与重入" >}}
  {{< card url="harness-evolution/" title="世界模型与 Harness 演化" icon="sparkles" subtitle="插件适应、因果证据与评估" >}}
  {{< card url="workflow-copilot/" title="工作流 Copilot" icon="light-bulb" subtitle="预测级联与建议的实验边界" >}}
{{< /cards >}}
