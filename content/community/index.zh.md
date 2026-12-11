---
title: 社区
---

LeapFlow 是开放开发的 alpha 软件。范围明确、附带只读证据的问题报告有助于复现和解决故障。

{{< cards >}}
  {{< card url="https://github.com/modelscope/leapflow" title="源码仓库 ↗" icon="code-bracket" subtitle="项目、版本与安装信息" >}}
  {{< card url="https://github.com/modelscope/leapflow/issues" title="问题报告 ↗" icon="exclamation-triangle" subtitle="复现步骤与环境" >}}
  {{< card url="https://github.com/modelscope/leapflow/pulls" title="Pull requests ↗" icon="git-pull-request" subtitle="聚焦变更与可复现验证" >}}
  {{< card url="../docs/reference/development/" title="验证指南" icon="wrench" subtitle="变更范围、结果评价与恢复" >}}
{{< /cards >}}

## 报告故障

1. 获取有界诊断：`leap doctor`、`leap config sources`、`leap daemon status`，以及受影响会话的 `/status`。
2. 记录版本与修订：`pip show leapflow` 或源码 commit。
3. 说明预期/实际行为，以及磁盘或设备是否发生变更。
4. 移除 token、私有 URL、用户内容与硬件标识。

会话隔离问题说明两个客户端的 workspace、profile 与预期身份，不附私有对话内容。

## 贡献要求

说明用户可见问题和最小有效变更，提供受影响与相邻流程的可复现检查。不公开凭据、私有数据、路径或内部记录。硬件贡献分别验证声明、观测和受控执行，结束后恢复临时配置与 grant。

## 改进文档

说明读者目标、前提、命令、预期结果和限制。使用可复现小例子，区分示意场景与测量结果。重组文档时保留既有 URL，保持内容自包含。
