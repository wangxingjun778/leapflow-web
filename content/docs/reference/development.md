---
title: Development and Verification
weight: 3
---

The repository uses `uv` for environments, `ruff` for lint, and `pytest` with `xdist` for a layered test suite. The default gate runs offline.

## Setup

```bash
make setup        # script permissions and environment
make sync         # uv sync --all-extras --no-extra leapspace
make space-sync   # opt in to the LeapSpace extra (PyQt6, cua-sandbox)
```

## Make targets

| Target | Runs |
|---|---|
| `make lint` | `ruff check` over source, benchmarks, tests, tools — mirrors the CI lint step |
| `make test` | `lint` + `test-unit` + `test-e2e` (offline default gate) |
| `make test-unit` | Mock layer: hermetic units and components (`-m "not e2e"`, parallel) |
| `make test-impact` | Mock layer scoped to what changed since `BASE`, plus always-on tiers (`tools/impact.py`) |
| `make test-full` | Everything, unselected |
| `make test-live` | Real layer against a real provider (`LEAPFLOW_LLM_*` credentials) |
| `make seed-cassettes` · `record-traffic` · `sync-fixtures` | Rebuild the offline replay store; capture provider traffic; derive mock shapes |

## Test layers

| Layer | Where | Boundary |
|---|---|---|
| Mock | `tests/test_*.py`, `tests/_fixtures/`, `tests/mock_signals/` | LLM and host replaced by recorded or scripted responses; hermetic |
| Journey | `tests/journeys/` | Real `leapd` subprocess; LLM served by a cassette proxy (replay / seed / record / live) |
| Regression | `tests/regression/` | Always-on guards for defects that shipped once |
| Contracts | `tests/test_architecture_contracts.py`, `test_inert_wiring_audit.py` | Dependency direction and wiring |
| Benchmarks | `tests/benchmarks/`, `src/benchmarks/` | Qualification suite contracts |
| Live | `tests/live/` | Real providers and devices; opt-in |

Journeys isolate environment non-determinism (`LEAPFLOW_MEMORY_INTEGRATION_ENABLED=0`, `LEAPFLOW_COPILOT_ENABLED=0`) so provider request fingerprints replay identically; see `tests/journeys/README.md`.

## Conventions a change must respect

- Every recovery entry point logs with `exc_info`; failures travel as `FailureEnvelope`.
- An `except` around a provider call wraps only that call; post-response bookkeeping lives outside and contains its own failures.
- Domain types are frozen dataclasses or `NamedTuple` — never exceptions.
- Comments and docstrings in English; type annotations on public APIs; no bare `except`.
- Engine files stay under 800 lines with a registered exception list; functions under 100 lines. New behaviour goes to a delegate component, never to `AgentEngine`.
- System prompt edits that move a known static header update `_KNOWN_STATIC_HEADERS` in `prompt_cache.py` in the same change; commitment-condition changes update `PrefixCommitmentConfig` and `test_prefix_commitment_enforcement.py`.
- Anything reporting runtime state resolves the engine through `RuntimeLeapService._active_engine()` / `SessionCoordinator.resolve_session_engine()`, never `ctx.engine`.
- Hardware docs and tests stay board-neutral; `src/` must not reference `temp/`.

## CI

`.github/workflows/ci.yaml` runs lint, fixture drift (`tools/sync_fixtures.py --check`), the real layer (journeys, regression, architecture contracts), the full mock layer, benchmark contracts, and native benchmark smoke profiles on a Python matrix; `live-e2e.yaml` and `nightly-live.yaml` run against real providers on schedule.

{{< source "Makefile" "pyproject.toml" ".github/workflows/ci.yaml" "tests/journeys/README.md" "tools/impact.py" >}}
