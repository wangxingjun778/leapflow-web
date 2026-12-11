---
title: 工作单元与节点技能
weight: 4
---

工作单元将设备、坐标系、操作边界与模型绑定到共同任务，为技能提供机械臂、夹爪、相机、TCP 和允许空间等上下文。

## 工作单元声明

人工维护的 YAML 位于配置档案的 `hardware/workcells/`。以下仅展示字段组，不是可直接运行的声明；设备标识、动作列表与所有物理数值必须按实际设备替换。

```yaml
workcell: piper_cell
roles:
  arm: robot_piper_arm
  gripper: robot_piper_arm
  camera: realsense_d435if
  camera.wrist: wrist_cam
frames:
  tcp: {parent: flange, procedure: tcp.offset}
  camera: {parent: base, procedure: handeye.eye_to_hand}
workspace:
  procedure: workspace.safe_box
  tool_cone_deg: 30
  bootstrap_box: {x: [150, 400], y: [-200, 200], z: [120, 400]}
home: {joint.j1.position: 0.0}
gripper_spec: {max_width_mm: 70, min_hold_width_mm: 3}
limits: {speed_pct_max: 30, default_speed_pct: 20, move_timeout_s: 20, max_steps: 64}
freshness: {drift_planar_mm: 8}
calibration: {max_tool_length_mm: 400}
models: {locator: grounding_sam}
grasp: {planner: top_down}
perception: {min_points: 40}
policy: {tick_hz: 50}
vision: {sync_tolerance_ms: 50, sync_attempts: 3}
policies:
  cube: {actions: {arm: [joint.j1.position, ...], gripper: [gripper.position]}}
calibration_target:
  {type: charuco, squares_x: 5, squares_y: 4, square_mm: 30, marker_mm: 22}
```

腕部相机父坐标系为 `flange`，固定相机为 `base`。`bootstrap_box` 与标定板尺寸必须实测，不能复制其他机器的限值。

## 角色与准入

角色名开放，允许 `[a-z0-9_.]`。首个点分段决定种类，例如 `camera.wrist` 属于 camera；技能请求确切角色。绑定设备随工作单元租用，含可写通道的设备随工作单元停止。未知字段被拒绝。

机械臂姿态、关节与夹爪位置需声明正 `tolerance`，夹爪还需正 `settling_time_s`，用于判断到达、稳定与阻塞。

## 几何与版本

坐标系和工作空间从版本化标定记录解析。计划标识所用版本；相关版本更新使计划失效。`parameters.depends_on` 使依赖更新后记录过期。`bootstrap_box` 仅供声明 `region: bootstrap_until_measured` 的技能在无工作空间记录时规划，也是 `calib.workspace` 的验证范围。

## 模型与技能

`models` 指定技能可查询的 model-service 设备，需求中表示为 `model:<name>`。替换检测器或策略属于声明变化；`adapt.spec` 描述策略在工作单元中的具身映射。

| 技能族 | 职责 |
|---|---|
| `calib.*` | Bring-up、TCP、工作空间、手眼、桥接、提升、确认与验证 |
| `perceive.locate`、`perceive.snapshot` | 基座坐标目标几何、被动采集 |
| `grasp.propose`、`grasp.verify`、`grasp.cycle` | 候选、验证与抓取循环 |
| `motion.sequence` | 带执行条件的运动程序 |
| `policy.run` | 学习策略的动作流 |
| `scene`、`survey`、`clip`、`episode` | 场景、视角、证据片段与 episode |

通过 `hw_skill_list` 检查当前角色、依赖与就绪条件下可用的技能。

## 运行与重载

节点规划技能，以计划摘要供审阅，执行遵循所选写入模式。`permit_required` 需要运行范围许可。主机工具为 `hw_skill_list`、`hw_skill_run`、`hw_skill_status`、`hw_skill_stop`，`hw_skill_label` 记录 episode 结果。

配置 episode 目录后，执行器运行记录到 `hardware/episodes/`，数据集由操作员整理。计划过期或标定版本被替换时拒绝执行，不静默重规划。编辑 YAML 不更新运行节点，需要通过 TUI 或受治理重载重新准入。
