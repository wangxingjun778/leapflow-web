---
title: 外设集成契约
weight: 11
description: Provider 与传输契约、声明驱动面板、同意、共享预览及采集所有权。
---

LeapBoard 从通道声明生成视图。设备种类仅用于分组，不决定权限。操作命令参见[外设预览与控制](../peripherals/)。

## 集成步骤

| 步骤 | 契约 |
|---|---|
| 发现 | `HardwareContextProvider.discover()` 枚举元数据，不采集或执行慢子进程 |
| 传输 | 实现 `open`、`close`、`read`、`write`、`probe`、`halt` |
| 媒体能力 | 帧通道实现可选 runtime-checkable `FrameTransport` |
| 注册 | 插件作用域注册或外部 entry point |
| 声明与准入 | 表示、隐私、效果、限值与生命周期决定资格 |

```python
async def read_frame(
    self, channel_id: str, *, max_width: int = 0, quality: int = 0
) -> FrameReading: ...
```

帧能力是旁路协议，不是第七个硬件方法。缺失时返回 `transport_not_frame_capable`。`FrameReading` 不同于标量 `Reading`，图像不进入标量 NDJSON 或 DuckDB 聚合。工厂注册于 `leapflow.hardware.providers`、`leapflow.hardware.transports`，内置名称优先。插件注册随作用域释放。

## 声明驱动面板

| 事实 | 展示 |
|---|---|
| 正采样率的 scalar | 值、趋势与 envelope |
| state | 状态值 |
| frame | 二进制预览 |
| 可写方向 | 从 envelope 导出的控制 |
| environment/personal 隐私 | 受同意约束的观察 |

`allowed_values` 生成选择框，min/max 与 quantization 生成滑块，否则使用普通输入。媒体采样率是采集上限，不是标量采样计划。发现与页面加载不启动采集。

## 读取同意

`none` 不增加隐私专属 grant；`environment` 与 `personal` 要求对应同意。审批缺失、异常或拒绝时在传输采集前拒绝。系统权限不替代运行时同意。

TUI 与发起预览的页面可以展示同一守护进程问题。浏览器仅呈现策略允许选项，并通过 `approval.resolve` 返回人类决定，不能授权其他请求或永久采集。原请求等待，退出时拒绝未解决问题。

适用会话同意族可覆盖同空间本地环境相机，麦克风独立；个人、远端和未知设备仍按设备处理。审计保留实际通道。Allow-once 仅返回单帧或单次电平，不连续采集。默认不发现屏幕；麦克风仅电平，不保留音频或播放。

## 共享预览

设备 I/O 锁内的一次上游采集服务多个查看者。每个查看者有独立租约，关闭仅释放自身，最后一个释放来源。空闲超时处理失联，不替代正常清理。单次读取不持有连续预览租约。

| 档位 | 宽度 | FPS | JPEG 质量 |
|---|---|---|---|
| 节省 | 640 px | 4 | 60 |
| 均衡 | 960 px | 8 | 75 |
| 细节 | 1280 px | 30 | 85 |

声明与配置限制请求，缓存选择包含档位。选择器是浏览器偏好，不是持久设置。`active`、`viewers`、`frame_age_ms` 报告实际采集，不从连接状态推断。

| 端点 | 契约 |
|---|---|
| `GET /api/media/ws` | 二进制 JPEG，仅解码与绘制最新帧 |
| `GET /api/media/frame` | 单帧及文字拒绝 |
| `GET /api/media/level` | 电平与浏览器有界波形 |
| `POST /api/media/release` | 释放调用者租约 |

RPC 对应 `hardware.preview.stream`、`release`、`status`，仍受 Board 访问与调用者作用域限制。

## 普通写入路径

`hardware.write_request` 的 `dry_run: true` 只预览，可能读取或 probe，不写执行器。实际请求按声明效果选择 `hw_configure`、`hw_actuate`、`hw_dispense`，浏览器不能选更低风险分类。普通 handler 负责可行性、行动描述、同意、审计与副作用，不创建第二条路径。先修复[就绪](../readiness/)缺口。

## 配置与主机指标

默认 provider 为 `yaml,host,media`，发射或远端发现需显式启用。`host_include`/`host_exclude` 过滤前缀，`media_screens` 默认 false，`media_microphones` 仅电平。`preview_max_fps`、`preview_max_width`、`preview_quality`、`preview_idle_timeout_s` 限制采集；`rediscover_interval_s: 0` 关闭自动扫描。配置变更需要所属运行时重启。

主机是只读设备，按可用性提供 CPU、内存、磁盘、网络、电池与温度，`psutil` 可扩展覆盖。缺少传感器保持缺失，不伪造零。目录过滤与限值可能省略条目，不是完整监控清单。

## 共享视觉与新鲜度

`FrameProducer` 提供 `grab(timeout_s)`、`capabilities()`，`FrameHub` 每来源一个 pump 保留最新 frameset，派生视图在生命周期锁外有界计算。设备 hold 管理寿命，断连仅释放自己的 hold。

`after_monotonic` 仅在来源进程有效。LHP 使用节点评估的 `max_age_ms` 与 `min_sequence`，不可满足返回 `frame_timeout`。`capture_rgbd` 保留对齐深度、内参和标定，默认等待调用后帧。接收时间不证明同时曝光；`CaptureGroup` 并发采集并报告偏差，不制造硬件同步。健康变化作为类型化元数据信号，不将图像加入标量历史或普通模型上下文。

## 编码与 ROS 所有权

可选 OpenCV/native depth 仅影响 JPEG 展示，不改变计量 RGB-D。Native depth 不对齐颜色，直方图颜色是相对排序。缺少 encoder 返回 `preview_encoder_unavailable`。线程安全 `PlaneEncoder.encode(plane, *, max_width, quality)` 注册于 `leapflow.hardware.vision_encoders`，调用期间借用输入，返回拥有的字节。

LeapFlow 持有相机时，LHP ROS sidecar 发布有界 `CompressedImage`，不再次打开相机。环境需同时含 LeapFlow、`rclpy`、`sensor_msgs`。订阅者不受逐个同意约束，部署需保护 DDS/SROS2 出站。该路径不提供计量深度或 `CameraInfo`。

ROS 驱动持有相机时关闭 LeapFlow SDK opener，通过 `ROS2Transport`/`RosImageProducer` 接收预览，不提供机器人技能的标定 `capture_rgbd`。不能同时运行两个所有者。硬件触发、GPU codec、共享内存、OS 与中间件迁移是独立工作。

## 节点操作

[部署](../deployment/)说明连接与配置档案范围内的 `leap hw stop`。正常关闭不认证物理停止、停放、断电或物体保持。退出后监测与远端控制不可用，应保持有人照看与独立干预。
