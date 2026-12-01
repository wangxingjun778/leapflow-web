---
title: Configuration and Secrets
weight: 3
---

Configuration is managed through `ConfigService`. Prefer its CLI/TUI surface over guessing fields or editing runtime-managed files.

## Inspect effective values and ownership

```bash
leap config sources
leap config list
leap config list llm --json
leap config show memory.working_max_tokens
leap config keys
```

A field's description reports its type, allowed scopes, effective value, and reload behavior. An environment override can continue to win after a durable profile write; inspect sources when a change appears ineffective.

Loading priority, highest first:

1. Process environment.
2. Workspace `.leapflow/config.yaml`.
3. Profile `profiles/PROFILE/config/*.yaml`.
4. User defaults `config/user.yaml` under the data root.
5. Built-in fallbacks.

## Profile versus workspace

```bash
LEAPFLOW_PROFILE=work leap --mock-host
leap config set memory.working_max_tokens 12000
leap config set memory.working_max_tokens 8000 --scope workspace
leap config unset memory.working_max_tokens --scope workspace
```

A workspace override is valid only for fields that permit that scope. Profile configuration, vault, and daemon resources live under `~/.leapflow/profiles/PROFILE/` by default. `LEAPFLOW_DATA_DIR` selects a different root.

Do not commit credentials, private keys, or local evidence into a workspace config. `llm.services` is profile-only: specialist declarations are deliberately not workspace-overridable.

## Selected current defaults

| Field | Current behavior |
|---|---|
| `llm.context_length` | Runtime default is 1,000,000 tokens; configure it to your actual provider/model limit |
| `memory.working_max_tokens` | **0** derives capacity from the active context window; a positive value is an explicit cap |
| `dashboard.enabled` | `true`; LeapBoard ships with the base runtime |
| `evolution.enabled` | `false`; governed plugin evolution is opt-in |
| `hardware.enabled` | `true`; passive enumeration does not authorize sensitive capture or writes |
| `tools.terminal_session_enabled` | `false`; persistent terminal sessions are opt-in |

Defaults can change. Read the installed field registry rather than copying these numbers into unrelated deployments. The older README/wiki's fixed memory-budget descriptions are not the current default.

## Model credentials

```bash
leap config llm set --base-url https://api.openai.com/v1 --model YOUR_MODEL
leap config llm key
leap config secret list
```

Secret refs can be stored without exposing their value in the shell:

```bash
leap config secret set secret://profile/models/chooser
```

With no value argument, the command prompts securely. `secret get` does not reveal plaintext unless explicitly requested with `--reveal`; use that option only in a private terminal. A secret ref is not itself permission to send data to an endpoint.

## Reload behavior

Inside the TUI, use the same arguments after `/config`. Some fields hot-reload; others require rebuilding daemon-owned objects. The field description is authoritative. A saved setting and successful runtime publication are distinct states, especially for specialist toggles.

Device and workcell YAML are hardware declarations, not ordinary engine settings. Validate them, then use the governed reload path; editing a file alone does not update a running workcell.

{{< source "src/leapflow/config.py" "src/leapflow/config_loader.py" "src/leapflow/config_service.py" "src/leapflow/layout.py" >}}
