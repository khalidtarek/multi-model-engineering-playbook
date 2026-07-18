# Integrating an Existing Project

Integration should add a controlled developer-tool layer around an existing
repository. It must not change application runtime behavior unless that change
is separately designed, reviewed, and approved.

## Choose an integration shape

| Shape | Best for | Trade-off |
|---|---|---|
| Sidecar checkout | Evaluation, pilots, or centrally managed orchestration | Contracts and project paths must be passed explicitly |
| Vendored subtree | A repository that wants versioned templates, package code, and tests together | Upstream updates require deliberate synchronization |
| Internal package built by the adopter | Multiple repositories sharing a pinned implementation | The adopter owns packaging, release, compatibility, and AGPL compliance |
| Shared orchestration service | Organization-wide routing and audit | Requires a new authorization, storage, isolation, worker, and operations layer |

The public repository does not include Python packaging metadata. Do not assume
that a package-index installation command exists. Start with a sidecar checkout
or a reviewed vendored copy; create internal packaging only when its ownership
and update process are explicit.

## Establish project boundaries

Before copying templates:

1. Identify the repository root and all independent subprojects.
2. Record the real test, build, lint, security, and release commands.
3. Classify data the models may see.
4. Define read, write, shell, network, credential, destructive, and external
   action policies.
5. Identify permanent human approval gates.
6. Decide where ignored runtime state and retained audit evidence will live.
7. Decide whether any external model may process proprietary code.

Never store credentials in a model catalog, task profile, brief, result, or
repository-tracked adapter configuration.

## Integrate contracts

Create a project-owned delegation directory, for example:

```text
.delegation-contracts/
  MODEL-CATALOG.json
  ROUTING-POLICY.json
  active/
  observations/
```

Add `.delegation/` to the project's ignore rules for volatile state. Keep
accepted briefs, results, review logs, approvals, and observations according to
the project's audit and data-retention policy.

Adapt these templates:

- [`AGENTS.md`](../templates/AGENTS.md) or
  [`CLAUDE.md`](../templates/CLAUDE.md) for concise repository instructions;
- [`DELEGATION-BRIEF.md`](../templates/DELEGATION-BRIEF.md) and
  [`WORK-CONTRACT.md`](../templates/WORK-CONTRACT.md) per task;
- [`TASK-PROFILE.json`](../templates/TASK-PROFILE.json) per route;
- [`MODEL-CATALOG.json`](../templates/MODEL-CATALOG.json) and
  [`ROUTING-POLICY.json`](../templates/ROUTING-POLICY.json) as controlled
  configuration;
- result, review, approval, handoff, queue, observation, and calibration
  records as the lifecycle advances.

Repository instructions should be short and durable. Put temporary scope in
the brief, not in always-loaded guidance.

## Map project evidence

For every task class, define:

- focused proof used during implementation;
- full acceptance proof used by the reviewer;
- paths and generated artifacts allowed to change;
- invariants that tests must not weaken;
- expected failure and rollback behavior;
- risk and minimum-skill floors;
- cost, latency, token, retry, and quota ceilings.

Populate a catalog only from dated evidence: official capability and pricing
sources, local qualification exercises, and independently verified outcomes.
Represent uncertainty through confidence and weaknesses rather than invented
precision. Vendor source links are cataloged in
[`references.md`](references.md).

## Connect the router

The least-coupled integration invokes the CLI and parses JSON:

```text
python3 -m delegation_manager validate \
  --kind task-profile \
  --path .delegation-contracts/active/TASK-PROFILE.json

python3 -m delegation_manager recommend \
  .delegation-contracts/active/TASK-PROFILE.json \
  --catalog .delegation-contracts/MODEL-CATALOG.json \
  --policy .delegation-contracts/ROUTING-POLICY.json
```

An embedded Python integration may import `ModelCatalog`, `RoutingEngine`,
`StateStore`, `validate_contract`, and calibration helpers. Pin the copied or
internally packaged playbook version and test upgrades against saved task
profiles before changing production routing.

## Connect a production dispatcher

Do not treat the reference `dispatch` command as a live runner. A production
dispatcher must perform this sequence:

1. Validate the task profile, routing decision, and exact approval record.
2. Confirm the approval identity, action, task, revision, scope, budget, and
   expiry against organizational authorization.
3. Block when required redundancy has no qualified reviewer.
4. Acquire a single-writer lease for an isolated working copy.
5. Translate permissions into the selected adapter's actual controls.
6. Enforce cumulative turns, tokens, cost, quota, latency, retries, response
   size, and wall-clock timeout.
7. Capture vendor request and session identity without retaining secrets or
   hidden reasoning.
8. Normalize success, failure, blockage, cancellation, and usage into
   `DELEGATION-RESULT.json`.
9. Release write ownership before independent review.
10. Run proof in the reviewed tree and require a new approval for landing.

The guarded methods in `delegation_manager.adapters` are building blocks. Their
Boolean `owner_approval` argument is a final programmatic stop after the
integration has validated a real approval record; it is not the validation
itself.

## Integrate CI

Recommended pull-request checks:

```text
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

For an adopting repository, also validate its local catalogs and task profiles,
run its real acceptance gate, and reject tracked credentials or volatile
`.delegation/` state. Keep live vendor evaluation opt-in and non-blocking.

## Integration acceptance checklist

- [ ] Application runtime has no accidental dependency on developer tooling.
- [ ] Every enabled model has dated capability, price, and local evidence.
- [ ] Adapter permissions and resume behavior were qualified at the installed
      runtime version.
- [ ] Approval validation precedes every live adapter call.
- [ ] Required reviewer absence blocks dispatch.
- [ ] Only one task owns repository writes.
- [ ] Every terminal attempt produces a valid result.
- [ ] Review reads the full diff and reruns proof.
- [ ] Total accepted-result cost includes implementation, review, and retries.
- [ ] Logs redact credentials, private paths, and proprietary content according
      to policy.
- [ ] Queue recovery reconciles state with the actual tree.
- [ ] Commit, merge, deployment, publication, and external writes remain
      explicit Owner actions.
- [ ] AGPL obligations for modified distribution or network operation were
      reviewed using [`LICENSE`](../LICENSE).
