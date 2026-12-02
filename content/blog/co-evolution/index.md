---
title: 'An environmental change is a hypothesis, not an instruction'
summary: 'How LeapFlow lets the harness adapt to what it observes without letting an observation become the authority to mutate the framework.'
date: '2026-11-05'
authors: [LeapFlow Team]
categories: [Research]
tags: [evolution, harness, capability, governance]
cover:
  image: 'cover.jpg'
  alt: 'Abstract branching paths of light converging into a single thread'
---

Every agent framework that runs long enough meets the same temptation. The environment changes — a new tool appears, a dependency is missing, a device is swapped — and the framework "helpfully" reconfigures itself. Six weeks later nobody can say why a plugin is installed, what it was supposed to fix, or whether the fix ever worked.

Environment–Harness Co-evolution is LeapFlow's answer to that temptation. The headline is one sentence: *an environmental change is an observable hypothesis, never authority to mutate the framework.*

## Signals in, deltas out

Everything starts as a typed signal. A new device, a changed dependency, an absent affordance — each enters the same pipeline as every other observation and is classified into a **typed, task-relevant delta**: a structural delta (something about the host changed) or an affordance delta (something the task needed is no longer available).

Two things are deliberately not enough on their own:

- an opaque "changed" hash, and
- a host fingerprint.

Neither can establish task compatibility, loss, or a need to evolve. A fingerprint tells you the host is different; it cannot tell you whether the difference matters to the task at hand.

## Resolve before you acquire

The step that prevents most unnecessary evolution is the one most frameworks skip. Before a delta can become a capability requirement, that requirement is resolved against the **live catalog**.

- A **satisfiable** requirement is recorded as a no-op. The capability already exists; nothing is installed.
- An **unmet, task-critical** requirement follows the typed capability-unavailable and recovery path, and only then opens a proposal.

No environment change may create a duplicate capability merely because it was observed. This is the single rule that keeps the catalog from filling with near-copies of things that already work.

## A proposal is not an installation

Once a proposal is open, policy and approval govern every subsequent step — plugin addition, change, disablement, or removal — and trust is earned through validation afterwards, exactly as for any other plugin. A proposal that proposes adding a plugin does not add a plugin. It asks.

That means the whole Progressive Trust ladder applies: a plugin that arrives through evolution starts at `DRAFT`, runs supervised, and promotes only on observed success. Evolution is not a shortcut around the ladder; it is one of the doors into it.

## The causal record is the product

The most important design choice is the one that produces nothing visible: the complete causal chain is preserved and queryable.

For each observed delta the ledger links:

- the source and before/after descriptors (redacted),
- evidence and requirement identifiers,
- the live-resolution result,
- policy and approval decisions,
- the affected plugin, version, and fiber,
- validation and trust outcomes,
- any rollback or retirement.

And critically, **a rejected gate, duplicate resolution, failed validation, or no-op is a first-class result, not missing telemetry.** A record that says "we saw X, resolved it against the live catalog, and found the capability already present" is proof of why the framework *did not* change. Dropping it would make the quiet days indistinguishable from the broken ones.

## The control plane is not the subject

To research this loop, LeapFlow ships an experiment control plane: environment sources, fault injection, and harness adapters. They are plugins like any other and drive only real production seams.

They may not register tools directly, hand-write observation or proposal records, impersonate approval, or introduce a parallel mutation path. Synthetic signals are explicitly enabled only in an experiment profile; production defaults remain unchanged until an operator opts in through the normal configuration surface.

The reason is simple. An experiment that mutates the framework through a side door has taught you nothing about the framework that runs in production.

## What we want to learn

The research question is not "can a framework adapt to its environment" — obviously it can. It is "can it adapt *accountably*": can every change be explained, reproduced, and reversed from the record alone. The design above is our current answer, and the [architecture page on learning and evolution](../../docs/architecture/evolution/) describes the runtime in more detail.

{{< source "docs/world_model_plugin_harness_evolution.md" "tests/test_evolution_lifecycle_e2e.py" "tests/test_capability_gap_detector.py" >}}
