---
title: 配置与密钥
weight: 3
---

配置命令显示有效值、允许的作用域与重载方式。保存配置不等于运行服务已采用该配置。

## 有效值与优先级

```bash
leap config sources
leap config list
leap config list llm --json
leap config show memory.working_max_tokens
leap config keys
```

字段描述包括类型、作用域、有效值与重载行为。优先级从高到低为：进程环境变量、工作区 `.leapflow/config.yaml`、配置档案 `profiles/PROFILE/config/*.yaml`、数据根目录下的 `config/user.yaml`、内置回退值。环境变量可能继续覆盖已保存的值。

## 配置档案与工作区

```bash
LEAPFLOW_PROFILE=work leap --mock-host
leap config set memory.working_max_tokens 12000
leap config set memory.working_max_tokens 8000 --scope workspace
leap config unset memory.working_max_tokens --scope workspace
```

仅允许相应作用域的字段支持工作区覆盖。配置、密钥库与守护进程资源默认位于 `~/.leapflow/profiles/PROFILE/`；`LEAPFLOW_DATA_DIR` 选择其他根目录。不要在工作区提交凭据、私钥或私有证据。`llm.services` 仅属于配置档案，不能由工作区覆盖。

## 部分默认值

| 字段 | 行为 |
|---|---|
| `llm.context_length` | 默认 1,000,000 tokens，应改为实际模型支持的限值 |
| `memory.working_max_tokens` | `0` 按当前上下文窗口推导；正值为显式上限 |
| `dashboard.enabled` | `true`，基础安装包含 LeapBoard |
| `evolution.enabled` | `false`，结构演化需显式启用 |
| `hardware.enabled` | `true`，被动枚举不授权敏感采集或写入 |
| `tools.terminal_session_enabled` | `false`，持久终端会话需显式启用 |

默认值可能随版本变化，以已安装字段描述为准。

## 模型凭据

```bash
leap config llm set --base-url https://api.openai.com/v1 --model YOUR_MODEL
leap config llm key
leap config secret list
leap config secret set secret://profile/models/chooser
```

不提供值参数时安全提示输入。`secret get` 默认不显示明文，`--reveal` 仅应在私有终端使用。持有密钥引用不等于获准向端点发送数据。

## 重载

TUI 的 `/config` 使用相同参数。部分字段立即生效，部分要求守护进程重启；先检查字段说明，再确认有效值和服务状态。设备与工作单元 YAML 是硬件声明，需要验证并通过受治理的重载路径应用，不能仅靠编辑文件更新运行中的工作单元。
