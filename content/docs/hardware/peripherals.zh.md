---
title: 外设预览与控制
weight: 9
---

LeapBoard 从声明生成外设面板，不为每个设备编写视图。实现参见[硬件扩展](../../extending/hardware/)，详细契约参见[外设集成](../peripheral-reference/)。

## 声明驱动展示

| 声明 | 展示 |
|---|---|
| scalar、正采样率 | 数值、趋势与限值带 |
| state | 状态 |
| frame | 二进制预览 |
| 可写方向 | 从 envelope 导出的输入控件 |
| environment/personal 隐私 | 受同意约束的读取 |

`device_class` 仅分组。`allowed_values` 对应选择框，min/max 与 quantization 对应步进滑块，否则普通输入。媒体采样率是采集上限；帧不进入标量存储。

```text
/board hardware
/board devices
/board device DEVICE_ID
/board preview DEVICE_ID [CHANNEL]
/board rescan
```

唯一 ID 前缀可用，歧义返回候选。默认发现不打开相机；页面不自动采集。

## 同意与租约

`none` 无隐私专属许可，`environment` 和 `personal` 分别需要对应读同意。缺失、异常或拒绝在采集前停止；平台权限不能替代同意。TUI 或请求来源页面可展示守护进程的审批，浏览器仅返回人类答案，不创建选择或自行批准。

同空间本地环境相机可复用适用会话同意族，麦克风独立；个人、远端、未知设备按设备。Allow-once 只返回单次采样。默认 `hardware.media_screens: false`，麦克风仅电平。

一次上游采集服务多个查看者，每个有独立租约。关闭释放自身，最后一个释放来源，默认 5 秒空闲超时处理失联。单次读不持有连续租约。

| 档位 | 宽度 | FPS | JPEG 质量 |
|---|---|---|---|
| 节省 | 640 px | 4 | 60 |
| 均衡 | 960 px | 8 | 75 |
| 细节 | 1280 px | 30 | 85 |

请求受声明和配置上限约束，浏览器偏好不修改持久设置。`active`、`viewers`、`frame_age_ms` 是实际状态。WebSocket 仅绘制最新 JPEG，不堆积 MJPEG；电平波形仅在浏览器有界保留。

## 控制

预览通过 `hardware.write_request`、`dry_run: true`，真实请求设 false，按声明效果进入普通 `hw_configure`、`hw_actuate`、`hw_dispense`。handler 负责可行性、同意、审计与副作用。浏览器请求不是授权，预览可能读取或 probe，但不写执行器。先修复[就绪](../readiness/)缺口。

## 配置与视觉

默认 provider 为 `yaml,host,media`；发射或远端 scanner 需显式启用。主机通道按可用性只读提供，缺失不伪造零。`host_include`/`host_exclude` 过滤前缀。预览默认最高 30 FPS、1280 px、质量 85、空闲 5 秒；`rediscover_interval_s: 0` 关闭自动重发现。变更需要所属运行时重启，先了解[节点关闭](../deployment/)影响。

`FrameHub` 每来源一个 pump，多消费者共享采集。跨 LHP 使用节点评估的 `max_age_ms` 与 `min_sequence`，不跨进程比较 monotonic 时间。`CaptureGroup` 报告偏差，不创造硬件同步。图像字节不进入普通 LLM 或标量历史。

OpenCV/native depth 仅用于展示，不改变计量 RGB-D；非对齐深度不能覆盖到颜色图作测量。编码器工厂实现 `PlaneEncoder.encode`，借用输入、拥有输出。

## ROS 2

LeapFlow 持有相机时，显式 ROS sidecar 经 LHP 获取 `CompressedImage`，不再次打开相机：

```bash
source /opt/ros/YOUR_DISTRO/setup.bash
export ROS_LOCALHOST_ONLY=1
python -m leapflow.hardware.vision.ros_bridge \
  --endpoint tcp://127.0.0.1:8767 --device camera_front \
  --channel camera.color.preview --token-file /path/to/private-token \
  --max-width 640 --quality 70 --fps 8
```

需兼容 `rclpy`、`sensor_msgs`，没有 pip ROS extra。部署保护 DDS/SROS2 出站；此桥接不提供计量深度或 `CameraInfo`。ROS 驱动持有相机时关闭 SDK opener，通过 `ROS2Transport`/`RosImageProducer` 接入预览。不能同时使用两个所有者。
