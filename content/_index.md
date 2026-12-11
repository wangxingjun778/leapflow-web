---
title: LeapFlow
type: editorial
summary: A signal-driven runtime for observation, task context, governed action, and evidence-based learning.
hero:
  eyebrow: Signal-driven agent runtime
  title: Learning and Evolving<br>from Actual Practice
  text: LeapFlow connects observations, task context, and actions across digital and physical environments. Procedures and capabilities are revised from retained evidence, with execution authority and observed effects evaluated separately.
  primary: {text: Get started, url: docs/getting-started/}
  secondary: {text: Read the architecture, url: docs/architecture/overview/}
  note: An open-source research and engineering project. Availability depends on the installed runtime, model services, and device configuration.
overview:
  eyebrow: Architecture
  title: Continuous observation.<br>Selective reasoning.
  text: Files, conversations, images, and device readings share event semantics without losing their domain-specific payloads. Purpose-based routing keeps high-rate sampling, private recording, and model-driven decisions on distinct schedules.
  diagram: leapflow-system-lite
  alt: Signals and context connect to the OODA decision loop, actions, hardware protocols, and learning.
  caption: A responsibility map. Solid connections describe observations and actions within a turn; dashed connections describe evidence and knowledge across turns.
  items:
    - title: Signals and context
      text: Typed admission and layered memory supply task-relevant evidence. Progressive Context Disclosure selects sufficient tools and context while preserving stable prompt prefixes.
      url: docs/architecture/signals/
    - title: One decision loop
      text: Observe, Orient, Decide, and Act separate continuous perception from model invocation. Streaming and buffered output reuse one execution and recovery path.
      url: docs/architecture/ooda/
    - title: Governed hardware access
      text: HCP describes devices and operations. LHP connects their owning nodes. Device limits, consent, and the declared write mode are enforced where actions take effect.
      url: docs/hardware/protocols/
learning:
  eyebrow: Learning and evolution
  title: Three paths from evidence to change
  text: A demonstration, an execution attempt, and an environmental change provide different information. Their processing paths share evidence and governance, but retain independent triggers and lifecycles.
  diagram: leapflow-learn-evolve
  alt: Demonstration learning, execution feedback, and capability evolution retain independent stages and causal records.
  caption: Demonstrations produce drafts; execution feedback produces knowledge and reviewable revisions; capability evolution resolves requirements before governing changes and verifying effects.
  items:
    - title: Demonstration learning
      text: Historical media supports task understanding, capability alignment, and evidence-linked DRAFT skills. Missing coverage remains explicit; importing media does not actuate hardware.
      url: docs/guide/skills/
    - title: Execution feedback
      text: Retained actions and outcomes form a session-scoped window for retrospective evaluation. Knowledge projections and reviewed document revisions remain distinct from execution authority.
      url: docs/architecture/evolution/
    - title: Capability evolution
      text: Resolve requirements against the live catalog first. Only applicable unmet needs may enter governed acquisition. Changes, no-ops, refusals, and unverified effects retain causal records.
      url: docs/architecture/harness-evolution/
surfaces:
  eyebrow: Use and deployment
  title: A shared runtime across environments
  items:
    - title: Terminal and repositories
      text: Streaming feedback, task queues, and isolated workspace sessions support coding and investigation. The quick start begins with a bounded read-only request.
      url: docs/recipes/repository/
    - title: Collaboration
      text: Platform adapters normalize inbound events and classify whether they should activate a decision. Outbound actions retain their own consent, audit, and uncertain-effect semantics.
      url: docs/extending/signals-and-gateways/
    - title: Workcells and devices
      text: Local and multi-node deployments share device declarations and operation contracts. Node skills keep perception, motion feedback, and controlled stopping close to devices.
      url: docs/hardware/
articles:
  eyebrow: Technical articles
  title: Methods, boundaries, and trade-offs
  link: {text: All articles, url: blog/}
start:
  title: Begin with a task you can inspect.
  text: Install the runtime, configure an available model, and examine a repository. Add integrations or hardware only when the task needs them.
  link: {text: Follow the quick start, url: docs/getting-started/}
---
