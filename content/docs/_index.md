---
title: LeapFlow Documentation
linkTitle: Documentation
sidebar:
  open: true
---

LeapFlow stands for **Learning and Evolving from Actual Practice**. It brings virtual, physical, and human signals into a unified observation boundary, assembles task-relevant context, and acts through governed tools and plugins.

Start with the terminal. Add desktop control, collaboration platforms, or hardware only when your workflow needs them.

<!--more-->

{{< cards >}}
  {{< card url="getting-started/" title="Quick Start" icon="rocket-launch" subtitle="Install, configure a model, and run a read-only task" >}}
  {{< card url="guide/" title="User Guide" icon="book-open" subtitle="TUI, sessions, configuration, models, and LeapBoard" >}}
  {{< card url="architecture/" title="Architecture" icon="cpu-chip" subtitle="Signals, context, OODA, recovery, and evolution" >}}
  {{< card url="hardware/" title="Physical AI" icon="cube" subtitle="HCP, LHP, node skills, cameras, and calibration" >}}
  {{< card url="extending/" title="Extend LeapFlow" icon="puzzle-piece" subtitle="Protocols, plugin development, and lifecycle contracts" >}}
  {{< card url="reference/" title="Reference" icon="code-bracket" subtitle="CLI, module map, verification, and implementation status" >}}
  {{< card url="recipes/" title="Recipes" icon="beaker" subtitle="Practical, scoped workflows" >}}
{{< /cards >}}

## Read the availability labels

These documents describe the **0.9.0+main source snapshot**, not a guarantee that every feature is enabled in your installation. Python dependencies, profile settings, platform capabilities, device declarations, and qualification evidence determine runtime availability.

- **Available surface:** implemented entry point or contract; inspect your live catalog before use.
- **Opt-in:** needs a dependency, configuration switch, or explicit consent.
- **Preview / shadow-only:** does not establish production readiness or authority to act.
- **Design intent:** an architectural direction, not a measured performance claim.

See [Implementation Status](reference/implementation-status/) for the baseline and known limitations.

{{< source "README.md" "src/leapflow/version.py" "pyproject.toml" >}}
