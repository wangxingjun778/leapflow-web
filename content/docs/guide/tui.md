---
title: TUI and Task Control
weight: 2
---

`leap` opens the primary interactive interface. Streaming responses, approvals, queued input, context usage, and session history share one prompt owner.

## Inspect before acting

```text
/help
/status
/tool
/model
/usage
/orient
```

`/tool` shows the live catalog; Progressive Context Disclosure may expose only a relevant subset to an individual model call. `/orient` reports layered orientation and pending re-entries rather than promising a fixed reasoning depth.

Use `/config` to inspect or mutate supported settings. `/model MODEL_NAME` switches the active model; ensure the endpoint actually serves it.

## Queue and cancellation

| Command | Meaning |
|---|---|
| `/queue` | Show queued tasks |
| `/queue clear` | Clear queued tasks |
| `/drop ID` | Remove one queued task |
| `/pause` | Pause **starting queued tasks** |
| `/resume` | Resume queue execution |
| `/cancel` | Cancel the running task |
| `/skip` | Skip the running task and continue the queue |
| `/attach [REQUEST_ID]` | Reattach to a turn that survived a lost daemon connection |

`/pause` is not a physical emergency stop, and cancellation is not proof that an external effect did not occur. If a send, file operation, or motion was already committed, inspect the result before repeating it.

The draft viewport limits visible rows, not input data. Long input should remain editable and scrollable while responses stream. Native IME composition is distinct from the committed draft buffer.

## Side questions and checkpoints

```text
/btw Explain this term without changing the main task.
/checkpoint
```

`/btw` is a read-only side question with separate conversation handling. It still calls the model. `/checkpoint rollback TURN_ID` changes files; review the target snapshot and scope before using it. A file checkpoint cannot undo a message sent to another service or a physical action.

## Scheduled tasks

Ask in chat to create a narrowly scoped scheduled task, then inspect it:

```text
/schedule
/schedule status TASK_ID
/schedule history TASK_ID
/schedule pause TASK_ID
/schedule resume TASK_ID
/schedule doctor
```

`/schedule run TASK_ID` fires a task immediately. `/schedule cancel TASK_ID` disables/cancels it. Scheduled execution does not gain authority beyond the normal tool and approval gates.

## Teaching is a separate namespace

Use `/teach start`, `/teach pause`, `/teach resume`, and `/teach stop`. Bare `/pause` and `/resume` control the task queue, not demonstration recording.

## Exit and persistence

`/exit` quits the client. Use [Sessions and leapd](../sessions/) to understand saved conversation identity, reconnect behavior, and daemon lifetime.

{{< source "src/leapflow/cli/commands/registry.py" "src/leapflow/cli/tui_app/app.py" "src/leapflow/cli/tui_app/input.py" >}}
