---
title: 技能教学与复用
weight: 6
---

LeapFlow 从有作用域的实时示范与已有视频中学习，保留可复用任务知识，并通过正常治理评估后续执行。学习许可与执行许可相互独立。

{{< diagram name="leapflow-learn-evolve" wide="true" alt="示范学习、执行反馈与能力演化各有独立触发和生命周期。" caption="示范产生草稿；执行经验产生知识与修订；需求经解析后才能推动能力改变。" >}}

## 导入示范

使用获准处理的媒体、支持相应多模态输入的主模型，以及运行时 `PATH` 中的 `ffmpeg` 与 `ffprobe`。先选择目标与技能：

```bash
leap teach --from-video ./demonstration.mp4 \
  --goal "记录示范中的装配过程" \
  --skill assembly-procedure
```

TUI 入口：

```text
/teach import ./demonstration.mp4 --goal "记录示范中的装配过程" --skill assembly-procedure
```

`--from-video` 可重复；`--skill` 选择已有技能或命名新草稿；`--workcell NODE/WORKCELL` 选择工作单元进行建议性对齐，不授予运动权限。媒体导入不能与实时记录的 `--resume`、`--timeout` 或 `--field` 混用。

导入验证来源作用域，获得结构化理解并评估贡献，可返回草稿、澄清、审阅提案或 no-op。它不启动记录器或执行器。图像输入模型接收有界采样帧；本地文件路径不证明推理在本地执行，证据披露仍受同意和服务资格约束。

## 解释结果

| 结果 | 应检查的内容 |
|---|---|
| 保留证据 | 理解或发布为何不完整，缺失观察仍未知 |
| 澄清或部分草稿 | 回答问题，或明确接受提供的部分草稿；建议阶段失败不必丢弃已有分析 |
| 新技能 | 联合验证的 `SKILL.md`、`task.json`，目标、条件、证据与未解决需求；初始为 `DRAFT` |
| 已有技能贡献 | 与目标版本绑定的修订提案，不静默重写 |
| 强化或 no-op | 未增加新过程，不应因此重复创建技能 |

历史视频、设备声明与新鲜场景观察分别支持不同判断。能力对应关系是建议，不能证明已标定几何、当前成功或执行权限。

## 实时教学

```bash
leap teach "在当前文档中创建每周总结"
```

```text
/teach start 在当前文档中创建每周总结
/annotate 下一步选择总结的保存位置。
/teach pause
/teach resume
/teach stop
/teach status
```

`/teach skip N` 标记近期噪声，`/teach discard` 丢弃当前记录。任务队列的 `/pause` 不控制教学。桌面教学要求可用观察后端和系统权限；遥操作与拖动示教有独立硬件条件。

记录保留作用域内事件与噪声标注，分析提取目标、步骤、条件与参数，不假设每次点击都符合意图。

## 检查与复用

```bash
leap skills list
leap skills show SKILL_NAME
leap skills audit SKILL_NAME
leap skills export SKILL_NAME -o skill.json
leap skills import skill.json
leap run --skill SKILL_NAME --step
```

分享前检查敏感内容。导入不授予执行许可。首次使用适合逐步监督；`--auto` 不能代替副作用判断或绕过更深运行时边界。

```text
/skill
/skill show SKILL_NAME
/skill curator
```

整理流程管理归档、重新激活、固定与更新建议。技能成熟度、插件信任、硬件通道信任相互独立；手动编辑不证明成功执行。物理复用仍依赖当前条件、操作所需标定、同意、许可与副作用验证。

## 执行反馈

```bash
leap evolve --session SESSION_ID --wait --timeout 180 --json
```

为指定会话完成证据边界并报告持久工作，不自动训练模型参数或授权插件改变。结构变化仍受 `evolution.enabled`、验证与审批约束。节点技能参见[工作单元](../../hardware/workcells/)，整体方法参见[学习与演化](../../architecture/evolution/)和[技术文章](../../../blog/learn-evolve/)。
