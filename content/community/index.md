---
title: Community
---

LeapFlow is alpha software developed in the open. The quickest route to a useful answer is a well-scoped issue with read-only evidence attached.

## Where to go

{{< cards >}}
  {{< card url="https://github.com/modelscope/leapflow" title="Source repository ↗" icon="code-bracket" subtitle="Code, releases, and the revision this documentation tracks" >}}
  {{< card url="https://github.com/modelscope/leapflow/issues" title="Issues ↗" icon="exclamation-triangle" subtitle="Defects with reproduction steps and environment" >}}
  {{< card url="https://github.com/modelscope/leapflow/pulls" title="Pull requests ↗" icon="git-pull-request" subtitle="Changes that follow the architecture contracts and verification gate" >}}
  {{< card url="../docs/reference/development/" title="Contributing guide" icon="wrench" subtitle="Setup, test layers, and the conventions a change must respect" >}}
{{< /cards >}}

## Report a defect

1. Run the bounded snapshot: `leap doctor`, `leap config sources`, `leap daemon status`, and `/status` in the affected session.
2. Record the LeapFlow version and revision (`pip show leapflow`, or the git commit for a source checkout).
3. Describe the expected and observed behaviour, and whether anything was modified on disk or on a device.
4. Redact tokens, access URLs, user content, and private hardware identifiers.

A cross-session leak — one TUI showing another's context figures or session id — is a release blocker; report it with the workspace layout of both clients.

## What a good contribution looks like

- A capability arrives behind an existing Protocol, with a test in the layer that owns its boundary.
- Failures are `FailureEnvelope` values; recovery entry points log with `exc_info`.
- Documentation here cites the file that owns each claim (`{{</* source */>}}` footers) and keeps hardware examples board-neutral.
- No artifact is left behind: a change restores the configuration it touched and removes any temporary grant, backup, or scaffold.

## Documentation

This site is built from `leapflow-web` with HugoBlox. Content lives in `content/docs`; `data/implementation.yaml` pins the source revision the `source` footers point at. To build locally:

```bash
pnpm install
pnpm run dev      # local server
pnpm run build    # hugo --minify, pagefind, link check
```

{{< source "AGENTS.md" ".github/workflows/ci.yaml" >}}
