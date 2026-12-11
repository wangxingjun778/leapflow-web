---
title: CLI 与 TUI 命令
weight: 1
---

先选择命令族，再通过 `leap --help` 或 `leap <command> --help` 查看当前安装支持的选项。

## 主入口 leap

`--mock-host` 使用进程内模拟平台，不模拟 LLM、不禁用编码工具、不隔离 shell。`--no-daemon` 让聊天在进程内运行。`--thinking` 启用模型推理模式，`--resume ID` 恢复原 workspace 的会话。

| 命令 | 用途 | 主要选项 |
|---|---|---|
| `leap teach [goal]` | 实时教学或有限媒体导入 | `--prompt`、`--goal`；实时：`--timeout`、`--resume`、`--field`；导入：可重复 `--from-video`、`--skill`、`--workcell` |
| `leap run [prompt]` | 执行技能 | `--skill NAME`、`--step`、`--auto` |
| `leap skills [action]` | `list`、`show`、`export`、`import`、`disable`、`delete`、`audit`、`sessions` | `-o`、`--limit` |
| `leap relearn <trajectory>` | 从已保存轨迹重新学习 | 查看安装版本帮助 |
| `leap host` | 管理观测 daemon 与 cua-driver | `start`、`stop`、`status`、`doctor`、`install` |
| `leap daemon` | 管理 leapd | `status`、`start`、`stop`、`restart` |
| `leap board [lens]` | 打开 LeapBoard；管理 server | `--port`、`--bind`、`--no-open`、`--all` |
| `leap evolve --session ID` | 评估指定会话保留证据 | `--reason`、`--wait`、`--timeout`、`--json` |
| `leap hw ...` | 硬件检查与干预 | 见下表 |
| `leap doctor` | 健康诊断 | `--fix`、`--section`；修复可能改变状态 |
| `leap config ...` | 检查与保存配置 | 见下表 |

## 有限示范导入

```bash
leap teach --from-video ./demonstration.mp4 \
  --goal "记录示范中的装配流程" \
  --skill assembly-procedure
```

重复 `--from-video` 提供有界集合。`--skill` 指定新技能或现有修订目标，`--workcell` 请求建议性能力对齐。导入使用主多模态模型与已准入证据，不启动实时 recorder，不写执行器。实时选项 `--resume`、`--timeout`、`--field` 不能与导入组合。

TUI 可用 `/teach import ./demonstration.mp4 --goal "记录示范中的装配流程" --skill assembly-procedure`。结果可能为证据保留、澄清、草稿、修订建议或 reinforcement/no-op。见[技能](../../guide/skills/)。

## 配置

| 子命令 | 用途 |
|---|---|
| `show [key]` | 有效配置或单字段 |
| `keys`、`list [prefix] [--json]` | 可写键与描述 |
| `sources` | 配置来源 |
| `get KEY`、`set KEY VALUE [--scope profile\|workspace]`、`unset KEY` | 持久读取/写入 |
| `llm show` | 当前 provider |
| `llm set` | 设置 endpoint、model、context、retry；密钥用 `--ask-api-key` 或 `llm key` |
| `llm services ...` | profile specialist 管理 |

workspace 写当前 `.leapflow/config.yaml`，profile 写 profile 配置。环境变量优先。密钥不放入命令行参数。

## 硬件

| 分组 | 命令 |
|---|---|
| 检查 | `list`、`describe`、`read`、`status`、`probe`、`replay` |
| 干预 | `estop`（无需审批）、`stop`、`pause`、`resume` |
| 声明 | `init`、`validate`（不加载）、`verify`（绑定 digest）、`commission`（受控首次写） |
| 节点与 fleet | `serve`、`fleet` 及 `reconnect` |
| 设置 | `board`（可打印标定板）、`permit-key`（Ed25519 密钥对） |

多数命令支持 `--json`。采样暂停、受控 halt 和节点关闭的含义不同，均不证明断电。

## TUI slash 命令

`/help` 提供说明与补全。检查、会话控制、服务管理与外部动作具有不同效果。

| 分组 | 命令 |
|---|---|
| 会话 | `/help`、`/clear`、`/exit`、`/status`、`/session`、`/host` |
| 任务控制 | `/cancel`、`/skip`、`/pause`、`/resume`、`/queue [clear]`、`/drop <id>`、`/attach` |
| 聊天 | `/model`、`/config`、`/usage`、`/orient`、`/tool`、`/run` |
| 教学 | `/teach start\|stop\|status\|pause\|resume\|discard\|skip`、`/teach import`、`/annotate` |
| 技能 | `/skill`、`/hub push\|pull\|search` |
| 插件 | `/plugin status\|plan\|reload\|disable\|enable\|generate` |
| Apps 与 gateway | `/app`、`/gateway` |
| 调度 | `/schedule status\|history\|cancel\|pause\|resume\|edit\|run\|doctor` |
| 文件 | `/checkpoint [rollback]` |
| 分析与设备 | `/board signals\|templates\|refresh\|pause\|resume\|stop\|status\|devices\|device\|preview\|rescan` |
| 健康 | `/doctor` |

管理插件变更遵循高风险审批。`PRODUCTION` reload 只可能获得窄范围豁免。`/pause` 控制队列启动，`/teach pause` 控制录制；取消不证明外部效果未发生，文件 rollback 不能撤销消息或运动。

## 其他可执行入口

| 命令 | 用途 |
|---|---|
| `leap-bench` | `list`、`doctor`、`run`、`resume`、`report`、`gate` |
| `leap-calib` | 仅计算 solver，不访问设备 |
