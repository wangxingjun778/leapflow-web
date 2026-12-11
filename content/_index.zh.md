---
title: LeapFlow
type: editorial
summary: 基于信号的智能体运行时，连接持续观察、任务上下文、受治理的执行与基于证据的学习。
hero:
  eyebrow: 基于信号的智能体运行时
  title: 从实际实践中<br>学习与演化
  text: LeapFlow 在数字环境与物理环境中连接观察、任务上下文和行动。系统依据保留的证据修订过程知识与能力，并分别评估执行授权和实际效果。
  primary: {text: 快速开始, url: docs/getting-started/}
  secondary: {text: 阅读系统架构, url: docs/architecture/overview/}
  note: 开源研究与工程项目。具体能力取决于已安装的运行时、模型服务和设备配置。
overview:
  eyebrow: 系统架构
  title: 持续观察，<br>按需推理。
  text: 文件、会话、图像和设备读数共享事件语义，同时保留各自的模态载荷。按用途分流，使高频采样、私有记录与模型决策遵循不同的调度边界。
  diagram: leapflow-system-lite
  alt: 信号与上下文连接 OODA 决策循环、行动、硬件协议和学习演化。
  caption: 系统职责视图。实线表示单轮中的观察与行动，虚线表示跨轮的证据与知识反馈。
  items:
    - title: 信号与上下文
      text: 类型化准入和分层记忆提供任务相关证据。渐进上下文披露（PCD）选择足够的工具与上下文，同时保持提示前缀稳定。
      url: docs/architecture/signals/
    - title: 统一决策循环
      text: Observe、Orient、Decide、Act 将持续感知与模型调用分离。流式输出与缓冲输出复用同一执行和恢复路径。
      url: docs/architecture/ooda/
    - title: 受治理的硬件访问
      text: HCP 描述设备和操作，LHP 连接设备所属节点。设备限值、用户同意及声明的写入模式在实际执行处接受检查。
      url: docs/hardware/protocols/
learning:
  eyebrow: 学习与演化
  title: 从证据到改变的三条路径
  text: 示范、执行尝试与环境变化提供不同的信息。三条处理路径共享证据与治理边界，但各自保留独立的触发条件和生命周期。
  diagram: leapflow-learn-evolve
  alt: 示范学习、执行反馈和能力演化分别组织处理阶段，并保留因果记录。
  caption: 示范产生草稿；执行反馈产生知识与可审阅修订；能力演化先解析需求，再治理必要改变并验证效果。
  items:
    - title: 示范学习
      text: 历史媒体支持任务理解、能力对齐与关联证据的 DRAFT 技能。未覆盖的部分仍被明确保留；媒体导入不会驱动硬件。
      url: docs/guide/skills/
    - title: 执行反馈
      text: 保留的行动与结果形成会话范围内的回顾评估窗口。知识投影、可审阅文档修订与执行授权保持独立。
      url: docs/architecture/evolution/
    - title: 能力演化
      text: 首先在实时能力目录中解析需求。只有适用且未满足的需求可以进入受治理的获取流程。改变、无操作、拒绝及未验证效果均保留因果记录。
      url: docs/architecture/harness-evolution/
surfaces:
  eyebrow: 使用与部署
  title: 不同环境，共享运行时
  items:
    - title: 终端与代码仓库
      text: 流式反馈、任务队列与隔离的工作区会话支持编码和调查。快速开始从有边界的只读请求出发。
      url: docs/recipes/repository/
    - title: 协作平台
      text: 平台适配器规范化入站事件，并判断其是否应触发决策。出站行动保留独立的同意、审计及不确定副作用语义。
      url: docs/extending/signals-and-gateways/
    - title: 工作单元与设备
      text: 本地与多节点部署共享设备声明和操作契约。节点技能将感知、运动反馈与受控停止保留在设备附近。
      url: docs/hardware/
articles:
  eyebrow: 技术文章
  title: 方法、边界与权衡
  link: {text: 全部文章, url: blog/}
start:
  title: 从可以检查的任务开始。
  text: 安装运行时，配置可用模型，再检查一个代码仓库。仅在任务需要时加入平台集成或硬件。
  link: {text: 按照快速开始操作, url: docs/getting-started/}
---
