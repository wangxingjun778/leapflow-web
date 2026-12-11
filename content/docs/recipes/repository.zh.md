---
title: 只读代码库调查
weight: 1
---

目标是理解陌生代码库并形成报告，不修改文件或执行外部动作。

## 前提

使用获准检查的代码库和已配置主模型，确认内容可以发送到该 endpoint。任务需要模型推理，但不请求其他出站操作。

## 开始

```bash
cd ~/work/some-repo
leap --mock-host
```

```text
总结该代码库的职责、入口和依赖。只读文件，不编辑、新建或删除文件，不运行改变状态的命令，不调用其他外部服务。区分已确认行为与需要继续调查的问题。
```

`--mock-host` 只替换桌面操作，不模拟模型、不禁用编码工具、不隔离 shell。文字请求约束预期工作流；仍需检查动作并拒绝越界变更。

## 预期结果

报告按职责、入口、依赖与未决问题组织。`/status` 显示本会话模型、上下文和平台，`/usage` 显示 token/cache。文件保持不变；审批取决于元数据与策略，不能仅依赖预期会出现提示。

## 继续调查

```bash
leap --resume SESSION_ID
```

```text
哪个模块拥有请求认证？比较它与错误分类的职责。
```

在原 workspace 恢复，核对新旧报告并解决不一致。检查 workspace diff 和新文件，空 checkpoint 列表不能证明没有工具改变状态。

## 结束

`/session pin SESSION_ID` 固定条目，`/session archive SESSION_ID` 从默认列表归档。共享 transcript 前移除密钥和私有路径。
