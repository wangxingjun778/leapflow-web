---
title: 快速开始
weight: 1
---

首次运行使用对话与代码工具，不涉及真实桌面控制或硬件运动。

## 环境要求

- Python 3.10 或更新版本，以及独立虚拟环境。
- 可用的 OpenAI 兼容模型端点，或单独配置的 Anthropic 原生端点。
- 模型支持任务需要的工具调用。

LeapFlow 仍处于 alpha 阶段。安装后通过 `leap --help` 确认当前版本的命令。

{{% steps %}}

### 安装

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install leapflow
```

从源码安装：

```bash
git clone https://github.com/modelscope/leapflow.git
cd leapflow
python -m pip install -e .
```

仅加入所需依赖。LeapBoard 已包含在基础安装中，参见[安装](../guide/installation/)。

### 配置模型

将 `YOUR_MODEL` 替换为端点实际提供的模型：

```bash
leap config llm set --base-url https://api.openai.com/v1 --model YOUR_MODEL
leap config llm key
leap config llm show
leap config llm set --context-length 128000
```

`llm key` 安全提示输入密钥。不要将密钥放入命令参数、提交的配置或截图。上下文长度应符合实际模型限值；示例中的 128000 不是能力声明。

### 执行只读任务

在待检查项目中运行：

```bash
leap --mock-host "概述这个代码仓库，不修改文件，不执行外部行动。"
leap --mock-host
```

`--mock-host` 仅模拟桌面平台操作，不模拟 LLM，不禁用代码工具，也不隔离任意 shell 命令。真实模型调用仍可能产生费用。

在 TUI 中检查：

```text
/help
/status
/tool
/usage
```

### 检查运行时

```bash
leap doctor
leap daemon status
```

对话和交互模式默认使用配置档案所属的 `leapd`。独立进程内运行可使用：

```bash
leap --no-daemon --mock-host "解释项目结构，不做任何修改。"
```

检查实际工作区是否出现变化。流畅回答与成功连接不能证明任务边界得到遵守。`/status` 显示当前会话，`/usage` 显示模型使用量。退出 TUI 不等于停止守护进程，参见[会话与 leapd](../guide/sessions/)。

{{% /steps %}}

## 后续工作流

- [TUI 与任务控制](../guide/tui/)：队列、取消与历史。
- [配置与密钥](../guide/configuration/)：配置档案与工作区作用域。
- [技能教学与复用](../guide/skills/)：学习示范。
- [设备接入](../hardware/onboarding/)：连接执行器前的声明与检查。
- [故障排查](../guide/troubleshooting/)：初始化与模型访问问题。
