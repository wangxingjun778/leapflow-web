---
title: CLI and TUI Commands
weight: 1
---

Run `leap --help` and `leap <command> --help` on your installed version; this page reflects the source snapshot and omits hidden flags.

## `leap` — entry point

Global flags (shared by `teach`, `run`, `skills`, `relearn`): `--mock-host` forces the in-process mock platform; `--no-daemon` runs the chat in-process instead of through `leapd`. `--thinking` enables LLM reasoning mode and `--resume ID` resumes a previous chat session.

| Command | Purpose | Notable options |
|---|---|---|
| `leap teach [goal]` | Interactive teaching mode | `--prompt`, `--goal`, `--timeout`, `--resume`, perceptual-field rule |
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
| Teach | `/teach start\|stop\|status\|pause\|resume\|discard\|skip`, `/annotate` |
| Skills | `/skill [show\|disable\|delete\|curator]`, `/hub push\|pull\|search` |
| Plugins | `/plugin [status\|plan\|reload\|disable\|enable\|generate]` |
| Apps and gateways | `/gateway`, `/app [list\|status\|connect\|disconnect\|remove\|events\|actions]` |
| Schedule | `/schedule [status\|history\|cancel\|pause\|resume\|edit\|run\|doctor]` |
| Files | `/checkpoint [rollback]` |
| Session analysis | `/board [signals\|templates\|refresh\|pause\|resume\|stop\|status\|devices\|device\|preview\|rescan]` |
| Health | `/doctor` |
| Sessions | `/session [archive\|pin\|unpin\|hide\|unhide]` |

Plugin mutations and `/plugin reload` require daemon mode and raise an approval prompt.

## Other executables

| Command | Purpose |
|---|---|
| `leap-bench` | `list`, `doctor`, `run`, `resume`, `report`, `gate` for the qualification suite |
| `leap-calib` | Compute-only LeapCalib solver CLI (no device access) |

{{< source "src/leapflow/cli/cli.py" "src/leapflow/cli/commands/registry.py" "src/leapflow/cli/commands/config.py" "src/benchmarks/cli.py" >}}
