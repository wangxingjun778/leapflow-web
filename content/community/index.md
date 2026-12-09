---
title: Community
---

LeapFlow is alpha software developed in the open. The quickest route to a useful answer is a well-scoped issue with read-only evidence attached.

## Where to go

{{< cards >}}
  {{< card url="https://github.com/modelscope/leapflow" title="Source repository ↗" icon="code-bracket" subtitle="Public project, releases, and installation information" >}}
  {{< card url="https://github.com/modelscope/leapflow/issues" title="Issues ↗" icon="exclamation-triangle" subtitle="Defects with reproduction steps and environment" >}}
  {{< card url="https://github.com/modelscope/leapflow/pulls" title="Pull requests ↗" icon="git-pull-request" subtitle="Focused improvements with reproducible validation" >}}
  {{< card url="../docs/reference/development/" title="Validation guide" icon="wrench" subtitle="Scope a change, evaluate outcomes, and prepare rollback" >}}
{{< /cards >}}

## Report a defect

1. Run the bounded snapshot: `leap doctor`, `leap config sources`, `leap daemon status`, and `/status` in the affected session.
2. Record the LeapFlow version and revision (`pip show leapflow`, or the git commit for a source checkout).
3. Describe the expected and observed behavior, and whether anything was modified on disk or on a device.
4. Redact tokens, access URLs, user content, and private hardware identifiers.

For a session-isolation issue, describe both clients' workspaces, profiles, and expected conversation identities without including private conversation content.

## What a good contribution looks like

- State the user-visible problem and the smallest change that addresses it.
- Include reproducible checks for the affected workflow and adjacent behavior.
- Keep credentials, private datasets, local paths, and internal development records out of public reports.
- For hardware, distinguish declaration checks, observation, and controlled actuation.
- Restore temporary configuration and grants after validation.

## Improve a guide

Identify the reader's goal, prerequisites, commands, expected results, and limitations. Prefer a small reproducible example to a broad feature claim. Separate illustrative scenarios from measured outcomes, and retain established page URLs when reorganizing a guide.

A guide should be self-contained, with clear explanations of supported behavior, usable examples, and explicit limits.
