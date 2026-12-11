---
title: 相机与感知
weight: 5
---

相机是受治理的二进制通道。帧属于带所有者、新鲜度与同意作用域的敏感证据。

## 声明与所有权

相机按普通设备声明，帧通道为 binary，传输声明可产生的编码。RealSense SDK 在设备所属节点打开设备时加载。

物理持有相机的节点采集帧。请求有界，使用 `vision.sync_tolerance_ms` 与 `sync_attempts`；严格同步依赖声明的能力，不保证任意设备同步。跨节点共享需同时启用工作单元 `share_frames` 和主机 `hardware.share_frames`。帧通道的 `hw_read` 返回元数据，图像字节留在调用者短期缓存。

## 感知技能

| 技能 | 行为 |
|---|---|
| `perceive.locate` | 按文本查询返回目标 ID 与毫米单位的基座几何，要求 `models.locator` |
| `perceive.snapshot` | 被动帧采集，普通快照为易失数据 |

目标 ID 会过期，行动前需按实际新鲜度重新观察。`perceive.locate` 不运动。

## 专用服务证据导出

通过 `hw_skill_run` 请求 `perceive.snapshot`，设 `export_evidence: true`。除两层共享配置外，还需要短期保留同意。结果是 opaque 会话 artifact ID，不自动附加到主对话模型；直接用这些 ID 调用 `model_query`。

`hardware.snapshot_evidence` 保留上限为 300 秒，同时受原生有效期限制；每会话 64 MiB，每 JPEG/PNG/WebP 帧 1 MiB。Artifact 私有、敏感、不可同步且绑定校验和，不可跨会话或工作区访问。配额满时拒绝新数据，不驱逐已有数据。过期、重启和取消写入不能续期权限。

## LeapBoard 预览

```text
/board devices
/board preview DEVICE_ID [CHANNEL]
```

列出设备不打开相机。预览取得同意后在有界租约内传送帧；浏览器不能自行授予同意。空白预览可能来自设备忙、租约过期、共享关闭或缺少二进制通道，应读取具体原因。

## 处理位置与标定

Loopback 可能代理到远端，不证明本地处理。敏感媒体要求与同意相符的处理位置。原生行动模型的 processor、decoder 与具身映射需独立验证，客户端格式不能添加服务不支持的能力。

感知变换仅解析 `valid` 标定，`drifted` 或 `insufficient_accuracy` 不可使用，参见[标定](../calibration/)。
