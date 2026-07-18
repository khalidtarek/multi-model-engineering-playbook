# Architecture and Repository Guide

The playbook is a vendor-neutral reference implementation and a set of durable
contracts. It routes work, records evidence, and places human approval between
verified results and consequential actions. It is developer tooling; it is not
an application runtime agent and does not replace a repository's build,
security, or release system.

## Repository anatomy

| Path | Responsibility | Intended consumer |
|---|---|---|
| `delegation_manager/` | Standard-library CLI, routing engine, adapters, state, calibration, and evaluation | Integrators and automation |
| `templates/` | Versioned JSON contracts and human-readable workflow records | Owners, implementers, reviewers, and tools |
| `docs/` | Normative operating guidance and implementation boundaries | Adopters and contributors |
| `examples/` | Worked single-task and sequential-queue lifecycles | First-time adopters |
| `tests/` | Unit, contract, routing, adapter, state, license, and documentation tests | Contributors and CI |
| `tests/fixtures/` | Fictional models, deterministic policies, scenario packs, miniature repositories, and sanitized adapter events | Offline evaluation |
| `PUBLIC_FILES.txt` | Exact allowlist for the public repository | Publishers and release reviewers |

Runtime-generated state belongs under `.delegation/`, which is ignored. It can
contain queue records and locks, but it must not become the only record of a
decision needed for review or recovery.

## What is executable

The Python package requires Python 3.11 or later and uses only the standard
library. Its executable behavior includes:

- validation of eight public JSON contract families;
- deterministic hard filters, balanced-value scoring, reviewer selection, and
  controlled exploration;
- disabled-by-default adapter discovery and guarded CLI/API/manual boundaries;
- atomic JSON state writes and conservative locks;
- observation assessment and calibration proposals;
- fourteen offline scenarios, three sanitized adapter replays, and guarded
  live-readiness preflight.

The following are specifications or extension points rather than completed
automation:

- `dispatch` stops after routing with `approval-required`;
- the CLI does not execute the entire queue lifecycle;
- the live evaluator does not call vendors;
- the bundled rubric does not call an independent judge model;
- the Boolean accepted by low-level adapter methods is not a complete approval
  authorization system;
- no web service, worker scheduler, database, package installer, or hosted
  deployment is included.

See [`orchestrator.md`](orchestrator.md) for the exact CLI boundary and
[`evaluation.md`](evaluation.md) for evaluation claims.

## Data flow

```text
Owner intent
    ↓
DELEGATION-BRIEF.md + WORK-CONTRACT.md
    ↓
TASK-PROFILE.json
    ↓
MODEL-CATALOG.json + ROUTING-POLICY.json
    ↓
ROUTING-DECISION.json
    ↓
approved vendor-specific adapter or manual handoff
    ↓
DELEGATION-RESULT.json + repository diff
    ↓
independent review + independently rerun proof
    ↓
APPROVAL.json
    ↓
Owner-controlled land/deploy/publish action
    ↓
DELEGATION-OBSERVATION.json
    ↓
CALIBRATION-PROPOSAL.json
```

The JSON contracts are the machine-readable interoperability surface. The
Markdown records make intent, findings, queue state, and handoffs reviewable by
humans.

## Trust boundaries

1. **Owner boundary:** commits, publication, deployment, credentials,
   destructive actions, external writes, and material scope changes remain
   human decisions.
2. **Router boundary:** eligibility and scoring recommend a model; they do not
   authorize execution.
3. **Adapter boundary:** every adapter must report what its runtime actually
   enforced. Requested permission is not proof of enforcement.
4. **Repository boundary:** an implementer's result is a claim. The actual diff
   and current tree are authoritative.
5. **Review boundary:** the reviewer must be independent of the implementer's
   active context and must rerun proof.
6. **Learning boundary:** only verified, attributed observations can influence
   calibration; promotions and permanent-gate changes are never silent.

Vendor configuration and permission surfaces differ. Qualification must use
the official sources cataloged in [`references.md`](references.md).

## Extension boundaries

An existing system can call the Python classes directly or invoke the CLI and
consume JSON. Production extensions normally add:

- validated approval records and organizational identity;
- a real dispatcher and vendor event normalization;
- cumulative token, cost, quota, turn, and timeout enforcement;
- a durable database or auditable object store;
- isolated workspaces and a single-writer lease;
- secret management, log redaction, metrics, and alerts;
- independent proof workers and explicit landing integrations.

Keep these extensions outside application runtime code unless the application
itself is deliberately the orchestration product. Integration guidance is in
[`integration-guide.md`](integration-guide.md); deployment shapes are in
[`deployment.md`](deployment.md).
