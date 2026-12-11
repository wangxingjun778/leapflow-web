---
title: 主机与节点部署
weight: 3
---

| 模式 | 描述 |
|---|---|
| 仅主机 | 边缘设备不运行 LeapFlow 节点 |
| 主机与节点 | 主机智能体与设备所属节点分别运行，适合分布式部署 |
| 仅节点 | 边缘节点独立运行 |

{{< diagram name="leapflow-hardware-stack" wide="true" alt="主机通过 LHP 访问多个设备所属节点，节点内使用 HCP 与南向适配器。" caption="单机是单节点情况。设备 SDK 与本地执行留在设备所属节点。" >}}

## 连接主机与节点

两端使用兼容版本。默认 `permit_required` 模式下，主机执行 `leap hw permit-key` 生成签名密钥，仅将公开 PEM 块复制到节点的 `host-permit.pub.pem`。私钥保留在主机配置档案。

新安装可生成私有连接 token；已有连接的 token 不应覆盖。准备好配置与日志目录后，在节点运行：

```bash
openssl rand -hex 24 > ~/.leapflow/.lhp-token && chmod 600 ~/.leapflow/.lhp-token
export LEAPFLOW_LHP_PERMIT_ISSUER_KEYS="$HOME/host-permit.pub.pem"
LEAPFLOW_LHP_TOKEN="$(cat ~/.leapflow/.lhp-token)" \
  leap hw serve --node-id edge01 --host 0.0.0.0 --port 8767 \
    --log-file ~/.leapflow/logs/lhp-node.log
```

其他机器可访问端口时必须配置 token。同机或隧道 loopback 可使用 `leap hw serve --node-id edge01`。缺少签发者公钥时不能验证执行许可；修正后若需要重启，应先了解停止影响。

主机注册节点：

```bash
export EDGE_LHP_TOKEN='YOUR_SHARED_TOKEN'
export LEAPFLOW_FLEET_NODES='[{"node_id":"edge01","endpoint":"tcp://NODE_ADDRESS:8767","token_env":"EDGE_LHP_TOKEN"}]'
leap daemon restart
leap hw list
```

token 通过 `token_env` 读取，不写入 settings；无 token 节点可省略该字段。

## 独立信任边界

| 项目 | 回答的问题 |
|---|---|
| `LEAPFLOW_LHP_TOKEN` | 谁可以连接 |
| 许可签发者公钥 | 节点能否验证请求或运行许可 |
| `leap hw verify --as` | 操作员是否确认当前设备声明 |

`observe_only` 拒绝写入；显式 `trusted_v1` 兼容模式不验证执行许可。连接认证、行动同意与设备限值独立，token 不授权物理任务。

## Fleet 监督

```bash
leap hw fleet reconnect
```

可指定节点重试注册，不必重启守护进程。不可达节点按配置的心跳周期重试。连接成功不证明标定或就绪。

## 停止节点

在节点上使用相同用户和配置档案：

```bash
leap hw stop
leap hw stop --node-id edge01
leap hw stop --timeout 60 --json
```

存在所属 systemd 用户服务时停止该服务，否则向已识别的 `serve` 进程发送 SIGTERM。重复停止返回 `not_running`，目标不明确时拒绝；超时返回失败，不发送 SIGKILL。

### 停止不等于断电或停放

正常关闭取消运行与租约，尝试声明的 halt，并释放采集、预览和设备连接。Piper halt 尝试带电原位保持；关闭 CAN 不发送 disable、reset、停放或松爪命令。机械臂可能仍带电，夹爪可能保留最后命令，断连后的姿态、保持力与物体保持均未验证。

节点退出后，本节点的监测、deadman 与主机远端控制不可用。保持设备有人照看，保留独立物理干预手段。输出区分清理完成与 `hardware_state_verified: false`。监督节点通过 `systemctl --user start <owning-unit>` 恢复，其他部署复用原 `serve` 命令。

升级后重启对应运行时并检查版本；重启节点具有上述物理影响。
