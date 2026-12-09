---
title: LeapFlow
type: landing
design:
  spacing: '0rem'
sections:
- block: cover-hero
  content:
    announcement:
      text: 'Learn & Evolve — from demonstrations to governed adaptation'
      link:
        text: Read the report
        url: blog/learn-evolve/
    title: 'Signals to Skills.<br />Practice to Intelligence.'
    text: 'An agent runtime for coding, collaboration, and governed physical AI. Demonstrations, execution evidence, and capability feedback provide the infrastructure for studying Physical Recursive Self-Improvement.'
    primary_action:
      text: Get Started
      url: docs/getting-started/
    secondary_action:
      text: Explore the Architecture
      url: docs/architecture/
- block: video-feature
  content:
    eyebrow: 'Watch'
    title: 'Physical AI in motion'
    text: 'A plan approved by digest, a permit signed, an arm that moves — the same runtime that writes your code and answers in your chat, end to end as one episode.'
    poster: media/shots/video-poster.jpg
    label: 'Video placeholder'
    caption: 'Robotic-arm operation recorded as a single episode, from plan approval to the last frame.'
    link:
      text: 'See how the loop works'
      url: '#loop'
  design:
    spacing:
      padding: ['3rem', 0, '5rem', 0]
- block: signal-thesis
  content:
    eyebrow: 'Design principle'
    title: 'One signal space, from the desktop to the robot arm'
    text: 'A file change, a chat message, a camera frame, and a joint reading are the same kind of thing to LeapFlow: typed signals. One pipeline, one set of rules, one path to knowledge.'
    steps:
    - name: Unify
      text: 'Virtual and physical sources share typed admission and provenance. Images, measurements, and messages retain their domain-specific payloads and processing.'
      chips: [typed signals, one pipeline, provenance]
    - name: Govern
      text: 'Admission checks privacy, scope, and classification. Actionable events may drive reasoning; private recording evidence stays scoped without broadcasting or automatically starting an LLM turn.'
      chips: [SNR gating, approval, audit]
    - name: Compound
      text: 'Retained evidence can support draft skills, reviewed revisions, and retrospective knowledge. Verified execution contributes to trust within the relevant lifecycle.'
      chips: [episodes, skills, trust]
    closing: 'Physical RSI needs exactly this ground: practice that can be observed, acted on safely, and learned from. LeapFlow is built as the infrastructure that loop would run on.'
  design:
    spacing:
      padding: ['6rem', 0, '5rem', 0]
- block: loop
  id: loop
  content:
    eyebrow: 'The loop'
    title: 'From observations to accountable adaptation'
    text: 'Explore six runtime responsibilities. Learn & Evolve connects them through three distinct chains: demonstration learning, execution feedback, and capability evolution.'
    items:
    - name: Observe
      tagline: Everything enters as a signal
      why: 'A camera frame, a joint reading, a file change, and a chat message must become observations in one space — gated and deduplicated before anything reasons about them.'
      foundation: 'Typed signals through one pipeline. Frames arrive via a frame hub with readiness and health checks; only admitted signals feed the OODA loop or compound into knowledge.'
      chips: [typed signals, SNR gating, frame hub, provenance]
      url: docs/architecture/signals/
    - name: Act
      tagline: One governed path to hardware
      why: 'Physical actions need declared bounds, scoped consent, and prompt intervention. Reads, individual writes, and leased skills have different execution responsibilities.'
      foundation: 'HCP defines device operations; LHP adds node routing and bounded observations. In permit-required mode, approved skills use signed single-use permits. Servo loops and halt stay local.'
      chips: [LHP, HCP, permits, local halt]
      url: docs/hardware/protocols/
    - name: Record
      tagline: Practice becomes evidence
      why: 'Useful feedback depends on retained observations, actions, outcomes, and explicit evidence gaps.'
      foundation: 'ActionRecorder captures execution events; SessionFinalizer seals session windows for durable evaluation. LearningBridge can add physical-attempt records. Raw teleoperation datasets follow a separate export path.'
      chips: [episodes, LearningBridge, capability observation]
      url: docs/architecture/evolution/
    - name: Distill
      tagline: Evidence becomes skill
      why: 'Demonstrations and attempted executions provide complementary evidence for procedures and improvements.'
      foundation: 'Finite media import produces evidence-linked DRAFT skill and task artifacts. Durable teachers evaluate retained execution windows and propose knowledge or reviewed document revisions.'
      chips: [media import, DRAFT artifacts, durable teacher]
      url: docs/architecture/evolution/
    - name: Trust
      tagline: Autonomy is earned
      why: 'Unattended action must be a fact about history, not a flag — and lost the way it was won.'
      foundation: 'Plugin trust rises on consecutive successes and falls on consecutive failures. Internal defects freeze it until explicit reset to DRAFT. Skill maturity, hardware-channel trust, and instance lifecycle remain separate.'
      chips: [DRAFT → PRODUCTION, observed success, scoped policy]
      url: docs/extending/lifecycle/
    - name: Evolve
      tagline: Change stays explainable
      why: 'An observed change is a hypothesis, never an instruction. It must survive resolution, policy, approval, and validation.'
      foundation: 'Resolve task-relevant requirements against the live catalog first. Govern unmet needs through policy, approval, and lifecycle control, then verify effects. No-op and rejected branches remain in the causal record.'
      chips: [resolution first, governance, causal chain, effect verification]
      url: docs/architecture/evolution/
    note: 'Learning infrastructure is implemented; sustained task improvement remains an empirical research question. Structural evolution is off by default. Model services, evidence coverage, optional dependencies, and workcell qualification determine availability.'
  design:
    spacing:
      padding: ['5rem', 0, '5rem', 0]
- block: trust-ladder
  content:
    eyebrow: 'Zoom in: stations 02 and 05'
    title: 'The two stations that make practice safe to repeat'
    text: 'Acting on hardware and earning autonomy are where self-improvement could turn into self-damage. Both are governed by mechanism, not by policy text.'
    steps:
    - name: DRAFT
      description: 'New or unproven. Generated candidates begin here and require governed use.'
    - name: CANDIDATE
      description: 'A consecutive success record supports the first promotion. Applicable consent remains.'
    - name: VERIFIED
      description: 'Further observed reliability. This level does not authorize physical writes.'
    - name: PRODUCTION
      description: 'Sustained reliability; eligible for specific policy exemptions such as plugin reload.'
    stack_eyebrow: 'Station 02 · hardware path'
    stack_title: 'LHP over HCP, down to the device'
    stack:
    - code: LHP
      name: LeapFlow Hardware Protocol
      description: 'Wire data plane between host and fabric node: bounded frames with per-frame freshness.'
      items: [leases, signed permits, local skills, node-local halt]
    - code: HCP
      name: Hardware Context Protocol
      description: 'Per-device contract: a declarative half (channels, units, envelopes, interlocks) and six executable methods.'
      items: [open, close, read, write, probe, halt]
    - code: Southbound
      name: Transports and vendor drivers
      description: 'Adapters that make a sidecar, an arm, a camera, or a model server appear as an HCP device.'
      items: [lhp, ros2, robot_arm, model_service, mcp, media · host, Piper, RealSense]
  design:
    css_class: 'dm-trust'
    spacing:
      padding: ['5rem', 0, '5rem', 0]
- block: practice-tabs
  content:
    eyebrow: 'In practice'
    title: 'One runtime, three surfaces'
    text: 'The same loop in a terminal, a group chat, and a workcell. Each surface adds signals and capabilities; none gets its own path to hardware or to trust.'
    items:
    - name: Coding and Research
      tagline: Files, repositories, shell, and web
      image: media/shots/coding.jpg
      alt: 'LeapFlow terminal session'
      text: 'A TUI session with streaming output, queued commands, and approvals — every tool under one context and recovery model.'
      points:
      - 'One context and approval model for every tool'
      - 'Progressive disclosure keeps provider-cache prefixes stable'
      - 'Recovery is typed, budgeted, and audited'
      url: docs/recipes/repository/
    - name: Collaboration
      tagline: IM platforms as signal sources
      image: media/shots/collab.jpg
      alt: 'LeapFlow in a group chat'
      text: 'Platform events enter as typed signals; the agent answers in the conversation and asks for approval where an effect would leave the chat.'
      points:
      - 'Conversations stay isolated per chat and workspace'
      - 'Inbound events are classified before they activate the agent'
      - 'Outbound effects follow the same approval and audit path'
      url: docs/extending/signals-and-gateways/
    - name: Physical AI
      tagline: Plans, permits, and devices
      image: media/shots/physical.jpg
      alt: 'LeapFlow hardware approval panel beside a robot arm'
      text: 'Declared devices support bounded observations and governed execution. In permit-required mode, approved node skills run under signed single-use permits.'
      points:
      - 'LHP over HCP with node-local skills'
      - 'Ed25519 single-use permits; halt never waits for the planner'
      - 'Hardware-channel trust and skill consent retain independent scopes'
      url: docs/hardware/
  design:
    spacing:
      padding: ['5rem', 0, '5rem', 0]
- block: collection
  content:
    title: 'Latest from the Blog'
    page_type: blog
    count: 3
    archive:
      enable: true
      text: 'See all posts →'
  design:
    view: blog-card
    css_class: 'dm-latest'
    spacing:
      padding: ['4rem', 0, '5rem', 0]
- block: cta-card
  content:
    title: Start with the foundation.
    text: 'Install LeapFlow, configure a model, and run a read-only task. Explore admitted evidence and supervised skills before enabling structural evolution.'
    button:
      text: Follow the Quick Start
      url: docs/getting-started/
  design:
    card:
      css_class: bg-primary-700
---

{{< source "src/leapflow/learning/media_import.py" "src/leapflow/evolution/session_finalizer.py" "src/leapflow/learning/plugin_trust.py" "docs/world_model_plugin_harness_evolution.md" >}}
