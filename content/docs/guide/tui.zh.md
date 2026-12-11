---
title: TUI 与任务控制
weight: 2
---

`leap` 打开交互式终端，支持流式反馈、工具检查、审批与任务队列。

## 检查状态

```text
/help
/status
/tool
/model
/usage
/orient
```

`/tool` 显示实时能力目录；PCD 可能仅向某次模型调用提供相关子集。`/orient` 报告分层定向与待处理重入，不承诺固定推理深度。`/config` 检查或修改支持的字段，`/model MODEL_NAME` 切换模型。

## 队列与取消

| 命令 | 含义 |
|---|---|
| `/queue`、`/queue clear` | 查看、清空任务队列 |
| `/drop ID` | 移除指定排队任务 |
| `/pause`、`/resume` | 暂停、恢复启动排队任务 |
| `/cancel` | 取消运行中的任务 |
| `/skip` | 跳过当前任务，继续队列 |
| `/attach [REQUEST_ID]` | 重新连接断连后仍在运行的轮次 |

`/pause` 不是物理急停。取消不能证明外部副作用未发生；消息、文件操作或运动已提交时，应先检查结果再重复。长输入在流式输出期间仍可编辑和滚动，视口限制不截断任务数据。

## 旁路问题与检查点

```text
/btw 解释这个术语，不改变主任务。
/checkpoint
```

`/btw` 是独立处理的只读旁路问题，仍调用模型。`/checkpoint rollback TURN_ID` 修改文件，使用前检查快照与范围。文件检查点不能撤销外部消息或物理行动。

## 定时任务

先在对话中提出明确、有限的定时任务，再检查：

```text
/schedule
/schedule status TASK_ID
/schedule history TASK_ID
/schedule pause TASK_ID
/schedule resume TASK_ID
/schedule doctor
```

`/schedule run TASK_ID` 立即触发，`/schedule cancel TASK_ID` 取消。定时执行仍受普通工具与审批约束。

## 教学与退出

`/teach start`、`/teach pause`、`/teach resume`、`/teach stop` 控制示范记录；裸 `/pause` 与 `/resume` 仅控制任务队列。`/exit` 退出客户端，不停止共享守护进程，参见[会话与 leapd](../sessions/)。
