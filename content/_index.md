---
title: LeapFlow
type: landing
design:
  spacing: '0rem'
sections:
- block: cover-hero
  content:
    announcement:
      text: 'Destination: Physical RSI — see what is already built'
      link:
        text: The loop
        url: '#loop'
    title: 'Signals to Skills.<br />Practice to Intelligence.'
    text: 'An agent runtime for coding, collaboration, and governed physical AI — built as the infrastructure for Physical Recursive Self-Improvement: an agent that gets better at acting in the physical world from its own practice.'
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
      text: 'Virtual and physical sources become typed signals with a common envelope. The same filter, compression, and retrieval apply to a chat message and a camera frame.'
      chips: [typed signals, one pipeline, provenance]
    - name: Govern
      text: 'Every signal is gated on entry, carries its origin, drives action under approval, and is retained as evidence. No source enters from a side channel.'
      chips: [SNR gating, approval, audit]
    - name: Compound
      text: 'Admitted signals persist as episodes, distill into skills, and settle as trust. Practice becomes a reusable asset instead of a log.'
      chips: [episodes, skills, trust]
    closing: 'Physical RSI needs exactly this ground: practice that can be observed, acted on safely, and learned from. LeapFlow is built as the infrastructure that loop would run on.'
  design:
    spacing:
      padding: ['6rem', 0, '5rem', 0]
- block: loop
  id: loop
  content:
    eyebrow: 'The loop'
    title: 'Six stations, every one already built'
    text: 'An agent that improves from practice runs this loop. Select a station to see what it requires and what LeapFlow ships today.'
    items:
    - name: Observe
      tagline: Everything enters as a signal
      why: 'A camera frame, a joint reading, a file change, and a chat message must become observations in one space — gated and deduplicated before anything reasons about them.'
      foundation: 'Typed signals through one pipeline. Frames arrive via a frame hub with readiness and health checks; only admitted signals feed the OODA loop or compound into knowledge.'
      chips: [typed signals, SNR gating, frame hub, provenance]
      url: docs/architecture/signals/
    - name: Act
      tagline: One governed path to hardware
      why: 'An agent that improves will act more, not less. Every device action passes the same contract, approval, and permit — and halt never waits for the planner.'
      foundation: 'LHP carries HCP requests to the fabric node. A device is declared once, a plan is approved by digest, and execution runs under single-use Ed25519 permits. Servo loops stay local.'
      chips: [LHP, HCP, permits, local halt]
      url: docs/hardware/protocols/
    - name: Record
      tagline: Practice becomes evidence
      why: 'What is not observed cannot compound. Every attempt — what was seen, what was done, and what came of it — persists as an episode.'
      foundation: 'LearningBridge persists episodes and capability observations at session end. Robot-side export is preview-grade pending qualification.'
      chips: [episodes, LearningBridge, capability observation]
      url: docs/architecture/ooda/
    - name: Distill
      tagline: Evidence becomes skill
      why: 'Recorded practice must become something callable: a procedure matched by trigger, run as a tool, and improved by later evidence.'
      foundation: 'The learning boundary segments trajectories, distils DistillationCandidates, and issues AdaptationVerdicts. Demonstrations enter the same path through teach mode.'
      chips: [distillation, AdaptationVerdict, teach mode]
      url: docs/architecture/evolution/
    - name: Trust
      tagline: Autonomy is earned
      why: 'Unattended action must be a fact about history, not a flag — and lost the way it was won.'
      foundation: 'DRAFT → CANDIDATE → VERIFIED → PRODUCTION on consecutive successes; demotion on failure; an internal defect freezes a plugin permanently. Trust is persisted per plugin.'
      chips: [DRAFT → PRODUCTION, per plugin, approval exemption]
      url: docs/extending/lifecycle/
    - name: Evolve
      tagline: Change stays explainable
      why: 'An observed change is a hypothesis, never an instruction. It must survive resolution, policy, approval, and validation.'
      foundation: 'Requirements resolve against the live catalog first; proposals need dual approval and install at DRAFT; every step — including no-ops — lands in a causal chain with rollback.'
      chips: [resolution first, dual approval, causal chain, rollback]
      url: docs/architecture/evolution/
    note: 'The stations are built; the loop is not yet closed. Evolution is off by default, every plugin mutation needs approval, and robot episode export is preview-grade.'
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
      description: 'Installed or generated by a user. Never runs unattended.'
    - name: CANDIDATE
      description: 'Some supervised success. Still asks before acting.'
    - name: VERIFIED
      description: 'Consecutive successes across sessions. Fewer approvals.'
    - name: PRODUCTION
      description: 'Sustained success. The only level exempt from reload approval.'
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
      text: 'A device is declared once, a skill is planned and approved by digest, then runs on the node under a signed single-use permit.'
      points:
      - 'LHP over HCP with node-local skills'
      - 'Ed25519 single-use permits; halt never waits for the planner'
      - 'Per-plugin trust decides what may run unattended'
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
    text: 'Install LeapFlow, configure a model, and run a read-only task. The first episode is recorded before the first skill is earned.'
    button:
      text: Follow the Quick Start
      url: docs/getting-started/
  design:
    card:
      css_class: bg-primary-700
---

{{< source "AGENTS.md" "README.md" "docs/world_model_plugin_harness_evolution.md" >}}
