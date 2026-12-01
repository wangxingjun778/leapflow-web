---
title: Models and Read-Only Specialists
weight: 5
---

The primary chat model drives the agent loop. Optional specialist services provide structured, read-only advice or perception output; they do not replace the chat model or execute generated actions.

## Primary providers

The base install uses an OpenAI-compatible transport. Native Anthropic Messages API support is available through the `anthropic` extra and provider discovery. Matching a model name does not prove an endpoint speaks a particular API format.

```bash
leap config llm show
leap config list llm
```

Inside the TUI, `/model` inspects or switches the active model. Configure context length, retries, and endpoint according to the provider you actually use. Provider adapters propagate usage, including cached tokens, so `/usage` can show meaningful cache metrics.

## Specialist declarations

For an existing, separately served OpenAI-compatible decision model, save `specialist.yaml`:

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

```bash
leap config llm services set chooser --file specialist.yaml
leap config llm services show chooser
leap config llm services check chooser
```

`show` and `check` without a fixture are local-only; they do not probe the endpoint. A declaration is not proof of availability, correctness, locality, or native model-head support.

For credentials, use a preexisting vault ref:

```yaml
auth: {mode: secret, ref: secret://profile/models/chooser}
```

Non-loopback endpoints need `allow_remote: true` and normal egress approval. A loopback proxy is not proof that processing stays local.

## Explicit endpoint checks

A `check --case FILE` uses a bounded synthetic fixture from the active workspace. It may call the endpoint after ordinary approvals. Its result establishes only the tested API/schema subset, not policy readiness or physical safety.

See the [Specialist Recipe](../../recipes/specialist/) for a complete fixture.

## Runtime tools and consent

- `config_model_service`: show, set, enable, disable, unset, and check declarations through ordinary configuration approval.
- `model_describe`: cached availability and task schemas.
- `model_query`: read-only grounding/grasp outputs, advisory decisions, hypothetical predictions, and retrospective teacher assessments.

Artifacts are opaque, caller-owned session cache IDs, not file paths, URLs, or inline base64. Generated calls remain data; they do not execute. Physical policy execution stays behind `hw_skill_*` and `policy.run`.

Unknown processing location refuses sensitive media/evidence. Known remote processing distinguishes text consent from evidence consent. A declared-local loopback service can share appropriately scoped consent, but the declaration must truthfully describe the actual processing location.

## Disable and revoke

```bash
leap config llm services disable chooser
leap config llm services enable chooser
leap config llm services permissions chooser
leap config llm services revoke chooser
leap config llm services unset chooser
```

Disabling preserves the declaration and discovery but refuses new calls and revokes old handles. Late results cannot regain authority after re-enable. It does not stop an external serving process. Revocation removes consent without disabling the service or changing primary chat.

No model download, serving-engine launch, deployment, or native/embodiment qualification is automated by this configuration surface.

{{< source "src/leapflow/domain/model_service.py" "src/leapflow/cli/commands/model_service_config.py" "docs/plugins/third_party_plugin_development.md" >}}
