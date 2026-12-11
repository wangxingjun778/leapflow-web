---
title: 机器人策略与 Episode
weight: 7
---

学习策略在节点上经普通技能执行链运行。推理不直接驱动设备，只有受约束的技能写入执行器。

## 策略作为设备

`robot_arm` 提供声明的机械臂操作。遥操作、相机、导出和策略执行需要对应依赖，应先查看设备与技能目录。

策略或感知服务器通过 `model_service` 作为 HCP 设备。HTTP 与显式 `backend: provider` 的部署条件不同，执行前分别验证服务后端、输出解释与具身映射。

```yaml
policies:
  cube:
    actions:
      arm: [joint.j1.position, joint.j2.position]
      gripper: [gripper.position]
policy: {tick_hz: 50}
```

`policy.run` 按配置频率消费动作块，跟踪动作的伺服留在固件。示例频率不是通用要求。

## Episode 记录

配置目录后，执行器运行的状态、命令与相机帧保留到 `hardware/episodes/`，用 `hw_skill_label` 标注结果。原始数据集、尝试摘要和短期图像证据保留策略不同。尝试摘要默认保留 90 天，原始导出按其存储配置管理；训练与分享前检查敏感性及允许用途。

`episode.record` 记录操作者驱动的运动，不发执行器命令，但全程持有工作单元设备租约并要求 `CONSENT_EACH_RUN`。跟随运动是示范证据，不是记录器发出的命令。

导出支持 Parquet、MP4，缺少依赖时可用 JSON 与单帧回退。离线训练独立于运行时；回顾评估读取保留会话事件，不要求导出原始数据集。参见[学习与演化](../../architecture/evolution/)。

## 原生模型与结果解释

VLA 或 world-action model 需要服务端兼容 processor 与 decoder。请求格式不能扩展原生行动表示。

| 结果 | 支持的结论 |
|---|---|
| `policy.run` 成功 | 动作块在技能条件下产生并消费，不证明任务成功 |
| 抓取或放置验证 | 由对应感知与抓取技能的实际证据决定 |
| `model_query` 教师评估 | 回顾建议，不是自动施加的训练信号 |
