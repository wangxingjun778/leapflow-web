---
title: Add a Read-Only Specialist
weight: 2
---

**Goal:** let the agent consult a separately served decision model for structured advice, without letting that model execute anything.

## Prerequisites

- A served OpenAI-compatible endpoint you control, reachable from the LeapFlow host.
- A task kind the runtime understands (`decision`, `grounding`, `grasp`, `teacher`, ...). `model_describe` lists what the installed runtime accepts.

## Declare the service

Save `specialist.yaml` in the workspace:

```yaml
schema_version: 1
provider: openai
base_url: http://localhost:8080/v1
model: your-served-model
task: decision
auth: {mode: none}
output: json_text
processing_location: unknown
limits:
  deadline_s: 5
  attempts: 1
  max_inflight: 1
  max_queue: 0
```

| Field | Why it matters |
|---|---|
| `task` | Selects the schema the service must satisfy; a mismatch is refused, not coerced |
| `processing_location` | `unknown` refuses sensitive media and evidence; declare `local` only if processing truly stays on the host |
| `limits` | Deadline, attempts, and queue bounds are enforced; a slow service degrades to "no advice", never to a hang |
| `auth` | Use `secret://profile/...` refs for credentials; never inline keys |

```bash
leap config llm services set chooser --file specialist.yaml
leap config llm services show chooser
leap config llm services check chooser
```

`show` and `check` without a fixture are local-only. A non-loopback `base_url` additionally needs `allow_remote: true` and ordinary egress approval.

## Interpret the local check

Without a case file, `check` validates the declaration locally; it does not establish endpoint availability or response quality. The expected result is a valid service declaration with its configured task, limits, and privacy requirements.

For a live check, inspect `leap config llm services check --help` and prepare a synthetic case that follows the installed schema. `--case FILE` may call the endpoint after approval. Record the observed response and compare it with the expected structure; this establishes only the tested API subset, not policy readiness or physical safety.

## Use it

- `model_describe` returns cached availability and task schemas.
- `model_query` returns read-only outputs: advisory decisions, grounding or grasp proposals, hypothetical predictions, retrospective teacher assessments.
- When outputs include artifacts, inspect their scope and expiry. They are advisory data, not executable instructions.

## Limits and cleanup

- It does not make the specialist a chat model; `/model` still selects the primary provider.
- It does not grant motion. Physical execution stays behind `hw_skill_*` and `policy.run` gates.
- It does not prove locality. A loopback proxy is not evidence that processing stays local; the declaration must describe the real location.

If the service was added only for evaluation, restore its previous enabled state or remove the temporary declaration using the installed service-management commands. Confirm the active listing afterward.
