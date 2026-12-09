---
title: CLI and TUI Commands
weight: 1
---

Run `leap --help` and `leap <command> --help` on your installed version; this page reflects the source snapshot and omits hidden flags.

## `leap` — entry point

Global flags (shared by `teach`, `run`, `skills`, `relearn`): `--mock-host` forces the in-process mock platform; `--no-daemon` runs the chat in-process instead of through `leapd`. `--thinking` enables LLM reasoning mode and `--resume ID` resumes a previous chat session.

| Command | Purpose | Notable options |
|---|---|---|
| `leap teach [goal]` | Live teaching or finite media import | `--prompt`, `--goal`; live: `--timeout`, `--resume`, `--field`; import: repeatable `--from-video`, `--skill`, `--workcell` |
| `leap run [prompt]` | Execute a skill | `--skill NAME`, `--step`, `--auto` |
| `leap skills [action]` | `list` (default), `show`, `export`, `import`, `disable`, `delete`, `audit`, `sessions` | `-o`, `--limit`, include pending suggestions |
| `leap relearn <trajectory>` | Re-learn from a saved trajectory | |
| `leap host` | `start` / `stop` / `status` ObservationDaemon; `doctor`, `install` cua-driver | |
| `leap daemon` | `status`, `start`, `stop [--force]`, `restart [--force]` | |
| `leap board [lens]` | Open LeapBoard; `stop` / `status` manage board servers | `--port`, `--bind`, `--no-open`, `--all` |
| `leap evolve --session ID` | Run the learning boundary for one session | `--reason`, `--wait`, `--timeout`, `--json` |
| `leap hw ...` | Inspect and intervene in hardware (below) | |
| `leap doctor` | System health diagnostics | `--fix`, `--section platform\|config\|connectivity\|state\|tools` |
| `leap config ...` | View and update configuration (below) | |

## Finite demonstration import

```bash
leap teach --from-video ./demonstration.mp4 \
  --goal "Document the demonstrated assembly procedure" \
  --skill assembly-procedure
```

Repeat `--from-video` to supply a bounded collection. `--skill` names the intended new skill or existing revision target; `--workcell` requests advisory alignment with declared capabilities. Import uses the primary multimodal model and admitted evidence. It starts no live recorder and issues no actuator commands. Live options `--resume`, `--timeout`, and `--field` cannot be combined with media import.

In the TUI, use `/teach import ./demonstration.mp4 --goal "Document the demonstrated assembly procedure" --skill assembly-procedure`. Review the result branch: retained evidence, clarification, draft publication, revision proposal, or reinforcement/no-op. See [Teaching and Reusing Skills](../../guide/skills/) for prerequisites and artifact boundaries.

## `leap config`

| Subcommand | Purpose |
|---|---|
| `show [key]` | Effective configuration, or one field |
| `keys` · `list [prefix] [--json]` | Writable keys, with descriptions |
| `sources` | Which files and environment supplied which values |
| `get KEY` · `set KEY VALUE [--scope profile\|workspace]` · `unset KEY` | Read and write durable configuration |
| `llm show` | Current provider settings |
| `llm set --base-url --model --context-length --max-retries` | Provider fields; use `--ask-api-key` or `llm key` instead of passing a key on the command line |
| `llm services ...` | Manage profile specialist services |

`--scope workspace` writes `.leapflow/config.yaml` in the current workspace; `profile` writes the profile config. Environment variables always win.

## `leap hw`

| Group | Commands |
|---|---|
| Inspect | `list`, `describe`, `read`, `status`, `probe`, `replay` |
| Intervene | `estop` (no approval required), `stop`, `pause`, `resume` |
| Declarations | `init`, `validate` (no load), `verify` (digest-bound), `commission` (controlled first write) |
| Node and fleet | `serve`, `fleet` with `reconnect` |
| Setup | `board` (printable calibration board), `permit-key` (Ed25519 keypair) |

Most commands accept `--json` for machine-readable output.

## TUI slash commands

Every command is a `CommandDef` in `cli/commands/registry.py` with a declared effect (`read_only`, `session`, `host_control`, `external`, `destructive`) and execution class; the TUI renders hints from the same registry.

| Group | Commands |
|---|---|
| Session | `/help`, `/clear`, `/exit`, `/status`, `/host [status\|start\|stop\|restart]` |
| Task control | `/cancel`, `/skip`, `/pause`, `/resume`, `/queue [clear]`, `/drop <id>`, `/attach [request_id]` |
| Chat | `/model [name]`, `/config ...`, `/usage`, `/orient`, `/tool`, `/run` |
| Teach | `/teach start\|stop\|status\|pause\|resume\|discard\|skip`, `/teach import <source> [--goal ...] [--skill ...] [--workcell ...]`, `/annotate` |
| Skills | `/skill [show\|disable\|delete\|curator]`, `/hub push\|pull\|search` |
| Plugins | `/plugin [status\|plan\|reload\|disable\|enable\|generate]` |
| Apps and gateways | `/gateway`, `/app [list\|status\|connect\|disconnect\|remove\|events\|actions]` |
| Schedule | `/schedule [status\|history\|cancel\|pause\|resume\|edit\|run\|doctor]` |
| Files | `/checkpoint [rollback]` |
| Session analysis | `/board [signals\|templates\|refresh\|pause\|resume\|stop\|status\|devices\|device\|preview\|rescan]` |
| Health | `/doctor` |
| Sessions | `/session [archive\|pin\|unpin\|hide\|unhide]` |

Plugin-management mutations require daemon mode and follow high-risk approval policy. A `PRODUCTION`-trust plugin can qualify for the reload exemption; trust does not authorize unrelated mutations.

## Other executables

| Command | Purpose |
|---|---|
| `leap-bench` | `list`, `doctor`, `run`, `resume`, `report`, `gate` for the qualification suite |
| `leap-calib` | Compute-only LeapCalib solver CLI (no device access) |

{{< source "src/leapflow/cli/cli.py" "src/leapflow/cli/commands/registry.py" "src/leapflow/cli/commands/teach.py" "src/leapflow/learning/media_source.py" "src/leapflow/cli/commands/config.py" "src/benchmarks/cli.py" >}}
