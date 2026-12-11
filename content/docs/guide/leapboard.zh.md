---
title: LeapBoard
weight: 7
---

LeapBoard 展示会话分析、信号健康与硬件外设。可从 TUI 打开会话分析，或独立检查可用视图。

## 打开

```bash
leap board
leap board --no-open
leap board status
```

```text
/board
/board signals
/board status
/board templates
```

先确认所选会话。聚合视图可汇总多会话，会话视图应仅报告选中会话。分析为空或使用量为零可能意味着缺少数据或连接问题，应与该会话的 `/status`、`/usage` 比较。

## 分析与服务器生命周期

| 入口 | 用途 |
|---|---|
| `/board refresh` | 重新分析当前会话或 watch |
| `/board pause`、`/board resume` | 暂停、恢复分析 |
| `/board stop` | 停止所选会话或 watch 分析 |
| `leap board status` | 列出 web 服务器实例 |
| `leap board stop` | 停止当前配置档案的服务器 |
| `leap board stop --all` | 停止该用户所有配置档案的服务器 |

CLI 的服务器停止与 TUI 的分析停止不可互换。`--all` 影响其他配置档案。

## 外设与预览

```text
/board devices
/board device DEVICE_ID
/board preview DEVICE_ID
/board rescan
```

列出外设不打开相机。预览在向浏览器发送帧之前取得敏感采集同意；浏览器不能代替用户批准。预览租约有界，由所属运行时管理。设备忙、租约过期、共享关闭或缺少二进制通道均可能造成无帧，应报告具体原因。

## 模板与访问

模板描述展示及分析视角。内置 YAML 随包分发，用户模板由 `/board templates` 管理。默认保持 loopback 绑定；扩大监听范围时需单独保护访问路径。生成 URL 与访问 token 属于敏感信息，不应出现在公开截图或文档中。
