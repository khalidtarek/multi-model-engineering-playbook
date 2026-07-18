# Multi-Model Engineering Playbook

A vendor-neutral, executable operating system for assigning software work across models without surrendering human accountability.

The complete lifecycle is:

**brief → profile → route → dispatch → result → review → proof → approval → land → learn**

An implementer's completion message is a claim, not acceptance. A versioned contract constrains the work, the router explains model selection, an independent reviewer reads the actual diff and reruns proof, and the human Owner authorizes consequential actions.

> This independent community project adapts ideas from Darren Hardy's delegation training and the Visionary/Integrator pattern from *Rocket Fuel*. It is not affiliated with or endorsed by the cited authors, vendors, or projects. Contributions and caveats are cataloged in [`docs/references.md`](docs/references.md).

## What is included

- A versioned task profile, skill matrix, balanced-value router, redundancy rules, and effective accepted-result cost model.
- Conservative observations, drift detection policy, autonomy proposals, and auditable user overrides.
- Permission-aware specifications and guarded adapter methods for Codex, Claude Code, OpenCode, Kimi Code CLI, xAI API, Gemini API, and Antigravity.
- Atomic local-state primitives, explicit session lineage, sequential-queue contracts, delta briefs, and a documented final coherence gate.
- Fourteen real prompt packs with variants, executable fixture repositories, sanitized replays, a deterministic rubric, and opt-in live preflight.
- Versioned JSON contracts for profiles, catalogs, decisions, results, observations, calibration, and approval.

Current models and prices are runtime inputs rather than rankings. Use official vendor catalogs such as OpenAI's [models documentation](https://developers.openai.com/api/docs/models), Anthropic's [models listing API](https://platform.claude.com/docs/en/api/models/list), and Google's [Gemini models API](https://ai.google.dev/api/models).

## Start here

1. Complete the dependency-free offline start in
   [`docs/getting-started.md`](docs/getting-started.md).
2. Choose an adoption shape and map project controls with
   [`docs/integration-guide.md`](docs/integration-guide.md).
3. Freeze [`templates/DELEGATION-BRIEF.md`](templates/DELEGATION-BRIEF.md) and
   create [`templates/TASK-PROFILE.json`](templates/TASK-PROFILE.json).
4. Populate and qualify [`templates/MODEL-CATALOG.json`](templates/MODEL-CATALOG.json);
   every model and adapter starts disabled.
5. Run `python3 -m delegation_manager recommend task.json`.
6. Follow the appropriate single-task, queue, recovery, review, or calibration
   procedure in [`docs/workflows.md`](docs/workflows.md).
7. Run the full gate in [`docs/testing.md`](docs/testing.md), then obtain Owner
   approval for landing or any permanent gate.

## Documentation paths

| Goal | Read |
|---|---|
| Understand the folders, executable surface, data flow, and trust boundaries | [`Architecture`](docs/architecture.md) |
| Clone, validate, run offline scenarios, and make a first recommendation | [`Getting started`](docs/getting-started.md) |
| Operate single tasks, queues, recovery, review, calibration, and live preflight | [`Workflow operations`](docs/workflows.md) |
| Add the playbook to an existing repository or internal platform | [`Integration guide`](docs/integration-guide.md) |
| Run locally, in CI, or design a production service extension | [`Deployment and operations`](docs/deployment.md) |
| Run tests, understand fixtures, add scenarios, and qualify adapters | [`Testing and verification`](docs/testing.md) |
| Diagnose routing, adapter, approval, lock, fixture, and packaging failures | [`Troubleshooting`](docs/troubleshooting.md) |
| Build, stage, push, and independently verify a new public repository | [`Publishing guide`](docs/releasing.md) |
| Review permissions, proof, and publication controls | [`Security checklist`](docs/security-checklist.md) |
| Contribute changes under AGPL-3.0-only | [`Contributing`](CONTRIBUTING.md) |

## Quick verification

```text
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

## Accountability

| Seat | Accountable for | Reserved decisions |
|---|---|---|
| Owner | Intent, risk appetite, disclosure, final acceptance | Commits, publication, destructive actions, external writes, credentials, production, and material scope |
| Visionary | Requirements, architecture, trade-offs, acceptance criteria | Proposes scope; does not inject it into a frozen build |
| Integrator | Challenges and implements the frozen work | Decides execution details inside approved scope |
| Reviewer | Full-diff review and independent proof | Rejects weak evidence; cannot accept self-report alone |

Only one occupant owns a seat—and the working diff—at a time. Parallel work is limited to read-only research or isolated copies; dependent repository writes remain sequential.

## Repository map

| Path | Purpose |
|---|---|
| `.gitignore` | Excludes local runtime and publication artifacts |
| `CONTRIBUTING.md` | AGPL reciprocity and contribution workflow |
| `LICENSE` | GNU Affero General Public License v3 |
| `PUBLIC_FILES.txt` | Exact public upload allowlist |
| `README.md` | Entry point and exact repository map |
| `delegation_manager/__init__.py` | Public Python package surface and version |
| `delegation_manager/__main__.py` | Reference command-line interface |
| `delegation_manager/adapters.py` | Disabled-by-default adapter registry and guarded CLI boundary |
| `delegation_manager/core.py` | Contracts, routing, calibration, and atomic state |
| `delegation_manager/evaluation.py` | Offline, replay, and live-preflight evaluation |
| `docs/adaptive-calibration.md` | Observation, autonomy, drift, and user-control policy |
| `docs/architecture.md` | Repository anatomy, data flow, trust, and extension boundaries |
| `docs/configuration-layers.md` | Instruction precedence and durable state |
| `docs/delegation-protocol.md` | Complete delegation and acceptance lifecycle |
| `docs/deployment.md` | Local, CI, and production-extension deployment guidance |
| `docs/evaluation.md` | Real prompts, deterministic rubric, target judging policy, suites, and reporting |
| `docs/getting-started.md` | Prerequisites, offline start, and first project recommendation |
| `docs/integration-guide.md` | Existing-project adoption and production-dispatch integration |
| `docs/interoperability.md` | Local delegation versus MCP and A2A |
| `docs/model-routing.md` | Task profiles, skill matrix, filters, scoring, and redundancy |
| `docs/orchestrator.md` | CLI, state, recovery, and extension boundaries |
| `docs/references.md` | Source catalog, contributions, licenses, dates, and caveats |
| `docs/releasing.md` | Clean allowlisted repository construction and hosted verification |
| `docs/security-checklist.md` | Permission, review, and publication controls |
| `docs/skills-plugins-agents.md` | Capability taxonomy and selection rules |
| `docs/testing.md` | Test levels, release gate, fixtures, and scenario extension |
| `docs/token-efficiency.md` | Measurable context and token policy |
| `docs/troubleshooting.md` | Common routing, adapter, approval, state, and release failures |
| `docs/vendor-adapters.md` | Seven permission-aware vendor adapters |
| `docs/workflows.md` | Operational single-task, queue, recovery, review, and learning workflows |
| `examples/delegation-cycle.md` | Generic end-to-end lifecycle |
| `examples/sample-feature-cycle.md` | Sequential feature queue and coherence example |
| `templates/AGENTS.md` | Integrator-facing repository guidance |
| `templates/APPROVAL.json` | Exact Owner approval record |
| `templates/CALIBRATION-PROPOSAL.json` | Proposed, unapplied calibration change |
| `templates/CLAUDE.md` | Visionary and reviewer guidance |
| `templates/DELEGATION-BRIEF.md` | Self-contained initial or delta brief |
| `templates/DELEGATION-OBSERVATION.json` | Verified outcome and attribution |
| `templates/DELEGATION-RESULT.json` | Versioned v2 terminal result |
| `templates/HANDOFF.md` | Durable cross-session state |
| `templates/ISSUES.md` | Deferred scope and findings |
| `templates/MODEL-CATALOG.json` | Disabled, unqualified multi-vendor catalog |
| `templates/QUEUE-PROGRESS.md` | Sequential queue ledger and coherence gate |
| `templates/REVIEW-LOG.md` | Finding dispositions and proof record |
| `templates/ROUTING-DECISION.json` | Explainable candidate and selection record |
| `templates/ROUTING-POLICY.json` | Balanced-value policy and permanent gates |
| `templates/TASK-PROFILE.json` | Task, skills, permissions, budgets, and proof |
| `templates/WORK-CONTRACT.md` | Human-readable frozen work contract |
| `tests/fixtures/eval-model-catalog.json` | Fictional offline model evidence |
| `tests/fixtures/eval-routing-policy.json` | Deterministic offline policy |
| `tests/fixtures/projects/layered_app/app.py` | Cross-layer feature fixture |
| `tests/fixtures/projects/layered_app/tests/test_app.py` | Cross-layer independent proof |
| `tests/fixtures/projects/legacy_repo/domain.py` | Simulated legacy-service domain fixture |
| `tests/fixtures/projects/legacy_repo/service.py` | Simulated legacy-service exploration fixture |
| `tests/fixtures/projects/legacy_repo/tests/test_service.py` | Simulated legacy-service flow proof |
| `tests/fixtures/projects/tiny_cli/app.py` | Routine and debugging fixture |
| `tests/fixtures/projects/tiny_cli/tests/test_app.py` | CLI behavior proof |
| `tests/fixtures/projects/web_api/app.py` | Security-boundary fixture |
| `tests/fixtures/projects/web_api/tests/test_app.py` | Adversarial path proof |
| `tests/fixtures/replays/adapter-events.json` | Sanitized terminal adapter traces |
| `tests/fixtures/scenarios.json` | Fourteen real prompt and feature packs |
| `tests/test_adapters.py` | Adapter qualification and approval tests |
| `tests/test_contracts.py` | Contract and permanent-gate tests |
| `tests/test_documentation.py` | Operational documentation coverage tests |
| `tests/test_evaluation.py` | Offline, replay, live, prompt, and blinding tests |
| `tests/test_license.py` | Canonical AGPL text and public-license declaration tests |
| `tests/test_routing.py` | Filters, scoring, redundancy, and determinism tests |
| `tests/test_state_calibration.py` | Atomic state, recovery, and autonomy tests |

`PUBLIC_FILES.txt` is authoritative. A public copy should contain those paths and no others.

## Design invariants

- Hard permission and capability filters run before optimization.
- Success means ready for independent review, not accepted or landed.
- Modified tests, weakened assertions, fabricated APIs, hardcoded success, swallowed errors, scope creep, and speculative abstractions are explicit review targets.
- JSON remains the interoperability source of truth; compact encodings are optional only after measurement.
- Permanent Owner gates cannot be removed by scoring, calibration, a user pin, or a model.
- No dependency installation, credential setup, vendor request, commit, publication, deployment, deletion, or external write occurs automatically.

## Current implementation limits

- `dispatch` prepares a routing decision and stops at the approval boundary; a production runner must connect the selected adapter and normalize its terminal result.
- Guarded adapter methods currently accept an explicit Boolean approval gate; a production runner must validate an approval record's identity, action, scope, expiry, and exact task/revision.
- Queue files and atomic state primitives are provided, but the CLI does not yet execute a complete queue state machine.
- Offline scenarios validate routing, refusal behavior, fixture proof, and rubric plumbing; they do not constitute live model benchmarks or independent-model judging.
- `eval compare` labels the available scenario count but does not yet calculate policy-specific benchmark metrics.
- The validator checks the public examples and core invariants but is not a complete JSON Schema implementation.
- `doctor` checks local executable/configuration and credential-variable presence; it does not verify CLI login or validate credentials with a vendor.
- The reference cost filter checks estimated initial-run budget; production use must enforce the total approved cost ceiling across implementation, review, and retries.
- A routing decision can report required redundancy with no available reviewer; production dispatch must treat that state as blocked.

These limits are publication blockers only if the repository is described more broadly than the code proves. Contributions closing them are welcome.

## License and contributions

Copyright © 2026 Multi-Model Engineering Playbook contributors.

The repository is licensed under **GNU AGPL v3 only** (`AGPL-3.0-only`).
Distribution of modified versions and remote network interaction with a
modified version can trigger corresponding-source obligations. The AGPL does
not require contributors to submit changes to this original repository; the
community workflow in [`CONTRIBUTING.md`](CONTRIBUTING.md) strongly encourages
upstreaming improvements.

See [`LICENSE`](LICENSE) for the controlling terms. This README is a practical
summary, not legal advice.
