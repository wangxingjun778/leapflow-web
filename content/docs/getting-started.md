---
title: Quick Start
weight: 1
---

This first run uses chat and coding tools without live desktop control or hardware motion.

## Prerequisites

- Python **3.10 or newer** and a virtual environment.
- An OpenAI-compatible model endpoint, or a separately configured native Anthropic endpoint.
- A model that supports the tool-calling behavior required by your task.

LeapFlow is alpha software. Inspect `leap --help` after installation to confirm the commands available in your release.

{{% steps %}}

### Install

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install leapflow
```

For a source checkout:

```bash
git clone https://github.com/modelscope/leapflow.git
cd leapflow
python -m pip install -e .
```

Only add dependencies you need. LeapBoard ships in the base install; it does not need a separate dashboard extra. See [Installation](../guide/installation/).

### Configure the model

Replace `YOUR_MODEL` with a model available at your endpoint:

```bash
leap config llm set --base-url https://api.openai.com/v1 --model YOUR_MODEL
leap config llm key
leap config llm show
```

`llm key` prompts securely. Avoid placing API keys in command arguments, committed configuration, or screenshots. Set the context budget to the endpoint's supported limit rather than assuming the runtime default matches your model:

```bash
leap config llm set --context-length 128000
```

The number above is an example, not a model capability claim.

### Run a read-only task

From the project you want to inspect:

```bash
leap --mock-host "Summarize this repository. Do not modify files or run external actions."
leap --mock-host
```

`--mock-host` replaces desktop platform operations with a mock host. It does **not** mock the LLM, disable coding tools, or sandbox arbitrary shell commands. A live model may still cost tokens.

Inside the TUI:

```text
/help
/status
/tool
/usage
```

### Check the runtime

```bash
leap doctor
leap daemon status
```

Chat and interactive mode use a profile-owned `leapd` by default. For an isolated in-process run:

```bash
leap --no-daemon --mock-host "Explain the project structure without changing anything."
```

The first task should produce a repository summary without local changes. Use `/status` to check the active session and `/usage` to inspect model usage; neither a fluent answer nor a successful connection proves that the requested boundaries were respected. Inspect your workspace for unexpected changes.

Exiting the TUI is different from stopping the daemon. See [Sessions and leapd](../guide/sessions/).

{{% /steps %}}

## Choose your next workflow

- [TUI and task control](../guide/tui/) for queued work, cancellation, and history.
- [Configuration](../guide/configuration/) for profile and workspace scopes.
- [Teach and reuse skills](../guide/skills/) for demonstrations.
- [Hardware onboarding](../hardware/onboarding/) before connecting actuators.
- [Troubleshooting](../guide/troubleshooting/) if initialization or model access fails.
