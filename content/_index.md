---
title: LeapFlow
type: landing
design:
  spacing: '5rem'
sections:
  - block: hero
    content:
      title: '<span class="hero-title-with-logo"><img src="images/icon.svg" alt="LeapFlow" class="hero-logo" /><span>Signals to Skills.<br />Practice to Intelligence.</span></span>'
      text: 'LeapFlow is a signal-driven agent runtime for coding, desktop workflows, collaboration, and governed physical AI. One OODA engine. Composable capabilities. Trust earned through evidence.'
      primary_action:
        text: Get Started
        url: docs/getting-started/
        icon: rocket-launch
      secondary_action:
        text: Explore the Architecture
        url: docs/architecture/
      announcement:
        text: 'Documentation baseline: 0.9.0+main · implementation-backed, qualification-aware'
        link:
          text: What's available
          url: docs/reference/implementation-status/
    design:
      spacing:
        padding: ['3rem', 0, '3rem', 0]
  - block: stats
    content:
      items:
        - statistic: One
          description: 'Unified signal and decision boundary'
        - statistic: Three
          description: 'Decision, learning, and evolution loops'
        - statistic: Protocols
          description: 'Capabilities composed as plugins'
    design:
      css_class: 'bg-gray-100 dark:bg-gray-800'
  - block: features
    content:
      title: Built for the Whole Workflow
      text: 'Start with a terminal conversation. Add only the capabilities your task needs.'
      items:
        - name: Coding and Research
          icon: code-bracket
          description: 'File, repository, shell, and web tools operate inside the same context, approval, and recovery model.'
        - name: Context That Fits the Task
          icon: magnifying-glass
          description: 'Progressive Context Disclosure retrieves relevant evidence while keeping provider-cache prefixes stable.'
        - name: Teach, Reuse, Improve
          icon: academic-cap
          description: 'Demonstrations become skill candidates; observed outcomes inform curation, knowledge, and trust.'
        - name: Governed Physical AI
          icon: cpu-chip
          description: 'Typed device declarations, node-local skills, signed permits, and leases connect planning to hardware.'
        - name: Collaboration as Signals
          icon: chat-bubble-left-right
          description: 'Gateway adapters normalize incoming events, isolate conversations, and govern outbound effects.'
        - name: Explainable Evolution
          icon: arrow-path
          description: 'Resolve live capabilities before proposing acquisition. Validation and approval control every mutation.'
  - block: cta-card
    content:
      title: Start Small. Expand Deliberately.
      text: 'Install LeapFlow, configure a model, and run a read-only task. Hardware and desktop control are separate onboarding steps.'
      button:
        text: Follow the Quick Start
        url: docs/getting-started/
    design:
      card:
        css_class: bg-primary-700
---
