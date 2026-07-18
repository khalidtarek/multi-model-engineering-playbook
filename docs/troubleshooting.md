# Troubleshooting

The CLI prints `ERROR <cause>` to standard error and exits with status 2 for
contract, JSON, filesystem, and guarded-operation failures. Preserve the input
and exact error, then correct the cause rather than weakening a gate.

## No eligible model

Symptoms:

```text
ERROR routing: no eligible model
```

Inspect every candidate using a less restrictive test profile or the Python
API, then check:

- model `enabled`, `installed`, `authenticated`, and `available`;
- context capacity, required tools, modality, and data class;
- requested permissions versus enforceable capabilities;
- estimated initial-run budget and remaining quota;
- minimum skills and risk-specific quality floor.

Do not enable an unqualified model merely to make routing succeed. Update
evidence, change the task honestly, qualify another model, or return `blocked`.

## Adapter unavailable

Run:

```text
python3 -m delegation_manager doctor --config adapters.json
python3 -m delegation_manager setup --vendor codex
```

`setup` returns an official reference and performs no installation. Check the
adapter key, executable discovery, enabled flag, and required credential
environment variable. An unavailable adapter is an environment/setup state,
not evidence that its underlying model is weak.

Vendor names, permissions, and resume behavior must be verified against
[`vendor-adapters.md`](vendor-adapters.md) and the official sources in
[`references.md`](references.md).

## Required reviewer unavailable

If routing reports:

```json
{
  "redundancy": {
    "required": true,
    "reviewer_available": false
  }
}
```

stop before live dispatch. Qualify an independent reviewer, reduce risk only
when the task facts justify it, split the task, or escalate to the Owner. The
reference CLI reports this state but does not enforce the production block.

## Approval rejected

Check:

- contract version and required fields;
- Owner identity;
- exact action;
- task and revision binding expected by the production integration;
- allowed scope and external-write setting;
- maximum cost;
- issue and expiration timestamps.

The public `approve` command validates the example contract shape. A production
authorization system must also authenticate the Owner and compare the record
with the requested action.

## Stale queue lock

Do not delete a lock reflexively:

1. confirm no worker still owns the task;
2. inspect the recorded owner and creation time;
3. compare the queue ledger with the repository revision and touched files;
4. preserve a recovery record;
5. use the state API's approved stale-lock recovery path;
6. acquire a new single-writer lease;
7. send a delta brief with unresolved findings and current proof.

Ambiguous ownership remains blocked. Queue recovery details are in
[`workflows.md`](workflows.md).

## Fixture test fails

Run the affected miniature repository directly:

```text
cd tests/fixtures/projects/tiny_cli
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Replace `tiny_cli` with the fixture named by the error. Fixture tests use the
standard library and should not require network or installation. Fix the
fixture or its proof; do not mark `independent-proof` passed manually.

## Contract validation fails

Validate one artifact:

```text
python3 -m delegation_manager validate \
  --kind task-profile \
  --path task.json
```

Supported kinds are `task-profile`, `model-catalog`, `routing-policy`,
`routing-decision`, `delegation-result`, `observation`,
`calibration-proposal`, and `approval`. Compare with the corresponding
template. Preserve older evidence under its original version instead of
rewriting history.

## Recommendation changed after an update

Compare old and new:

- catalog and policy revisions;
- capability, confidence, weakness, pricing, quota, latency, retry, and
  acceptance evidence;
- task risk, novelty, minimum skills, context, permissions, and budgets;
- candidate exclusion lists;
- score weights, quality floors, and exploration;
- deterministic tie-breaking.

Replay saved non-sensitive task profiles before deployment. Treat a changed
selection as a review event, not automatically as a regression.

## Live evaluation does nothing

This is expected after a successful live preflight. The bundled evaluator
checks approval, bounds, and adapter readiness, then reports:

```text
Preflight only; reference implementation does not send vendor requests.
```

A separate production extension must call guarded adapters, normalize results,
enforce cumulative cost, run blinded judging if claimed, and independently
prove fixture changes.

## Import or module error

Run the module from the repository root:

```text
python3 -m delegation_manager --version
```

The repository is not currently an installable package distribution. For
another working directory, use a reviewed sidecar command, vendor the source,
or build an internal package as described in
[`integration-guide.md`](integration-guide.md).

## Public-package verification fails

Check that:

- every path in `PUBLIC_FILES.txt` exists and is non-empty;
- no unlisted file is included in the public copy;
- the README repository map matches the manifest exactly;
- Markdown links target allowlisted files;
- the license remains the canonical AGPL text;
- documentation does not reference private publication artifacts;
- tests, contracts, offline scenarios, and replays pass.

Follow [`releasing.md`](releasing.md) to reconstruct a clean package rather
than deleting files from a mixed working directory.
