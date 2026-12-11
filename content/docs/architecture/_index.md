---
title: Architecture
weight: 3
sidebar:
  open: true
---

The architecture is organized around one question: **how does observed evidence become a safe, useful action?**

{{< cards >}}
  {{< card url="overview/" title="System Overview" icon="squares-2x2" >}}
  {{< card url="signals/" title="Signal Boundary" icon="signal" >}}
  {{< card url="context/" title="Context, Memory, and Cache" icon="rectangle-stack" >}}
  {{< card url="ooda/" title="OODA and Execution Depth" icon="arrow-path" >}}
  {{< card url="safety/" title="Approval and Recovery" icon="shield-check" >}}
  {{< card url="evolution/" title="Learning and Evolution" icon="sparkles" >}}
{{< /cards >}}

Read the system overview first, then follow an observation through context assembly, decision, and execution. Learning and evolution describe separate feedback workflows. The figures map responsibilities rather than a universal event sequence or a measured control frequency.

## Design references

These detailed references explain the design behind the guides, with experimental capabilities and non-claims distinguished from current operation.

{{< cards >}}
  {{< card url="ooda-framework/" title="The Adaptive Learning Loop" icon="arrow-path" subtitle="Acquisition, execution, evolution, and context-learning attention" >}}
  {{< card url="adaptive-depth/" title="Adaptive-Depth Execution" icon="rectangle-stack" subtitle="Bounded frames, persistent orientation, and governed re-entry" >}}
  {{< card url="harness-evolution/" title="World Models and Harness Evolution" icon="sparkles" subtitle="Plugin-based adaptation, causal evidence, and evaluation" >}}
  {{< card url="workflow-copilot/" title="Workflow Copilot Design" icon="light-bulb" subtitle="Preview prediction cascade and speculative workflow hints" >}}
{{< /cards >}}
