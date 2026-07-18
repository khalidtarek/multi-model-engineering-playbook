# Workflow Operations

The same lifecycle governs every task:

**brief → profile → route → dispatch → result → review → proof → approval → land
→ learn**

The detailed protocol is in [`delegation-protocol.md`](delegation-protocol.md).
This guide explains how to operate its common workflow variants.

## Single-task workflow

1. **Brief:** assign a stable delegation ID; record the starting revision,
   allowed and denied paths, interfaces, non-goals, permissions, failure
   behavior, and exact proof commands.
2. **Profile:** express task class, risk, novelty, weighted skills, minimum
   skills, tools, data class, permissions, and budgets.
3. **Route:** validate the profile, run hard filters, inspect all exclusions,
   and preserve the routing decision.
4. **Dispatch:** validate current approval and translate generic permissions
   into adapter-specific controls. Give one implementer ownership of the
   allowed diff.
5. **Result:** require a v2 result for every terminal state, including failure,
   blockage, cancellation, usage, cost, permissions, touched files, and proof.
6. **Review:** use an independent context to compare brief, result, and full
   diff; challenge tests, APIs, errors, scope, and abstractions.
7. **Proof:** rerun focused and full acceptance commands in the reviewed tree.
8. **Approval:** bind the Owner's decision to the exact action and reviewed
   revision or diff.
9. **Land:** perform only the approved commit, merge, deployment, publication,
   or external write and record its identifier.
10. **Learn:** record the verified outcome and attribution; calibration may
    propose a change.

The worked example is [`delegation-cycle.md`](../examples/delegation-cycle.md).

## Read-only research workflow

Research can run in parallel only when contexts and outputs are isolated:

1. Freeze one question and evidence standard per researcher.
2. Deny repository writes, external writes, credentials, and destructive
   actions.
3. Give each researcher a separate context or temporary copy.
4. Require concise findings with file references or canonical external
   sources.
5. Synthesize disagreements in one review context.
6. Return a plan or decision record; do not let research sessions land code.

Verbose research should not contaminate an implementation session. Preserve
only decisions, evidence, unresolved questions, and the next action.

## Sequential queue workflow

Use a queue when later changes depend on earlier accepted changes.

1. Order tasks by dependency in
   [`QUEUE-PROGRESS.md`](../templates/QUEUE-PROGRESS.md).
2. Assign exactly one write owner.
3. Run the complete single-task workflow for the first task.
4. Record its accepted revision, result, review verdict, and remaining
   findings.
5. Give the next task a fresh or delta brief based on the accepted dependency.
6. Repeat without overlapping write ownership.
7. After the final item, enter `COHERENCE-REVIEW`.
8. Run the full repository gate, verify cross-task interfaces, search for dead
   references and duplicated abstractions, and reconcile all findings.
9. Mark `COMPLETE` only after Owner approval of the combined tree.

The CLI `queue` command atomically records a JSON state object containing a
safe `queue_id`; it does not parse the Markdown template or execute a queue
state machine. A production queue runner must implement transitions, leases,
reconciliation, and the final coherence gate. See
[`sample-feature-cycle.md`](../examples/sample-feature-cycle.md).

## Failure and resume workflow

1. Preserve the failed or blocked result and the relevant bounded logs.
2. Identify the cause category: brief, permission, environment, vendor,
   implementation, proof, or Owner decision.
3. Retry only after changing a cause. A repeated identical prompt is not a new
   strategy.
4. Reuse the delegation ID, increment the attempt, and record the prior
   session.
5. Send a delta brief containing accepted work, unresolved findings, changed
   scope or permissions, current files, and current proof.
6. If reliable session resume is unavailable, start a new session and record
   `new-session-with-delta`.
7. Reconcile the current tree before granting write ownership.

A material scope or interface change returns to the Owner. It is not silently
converted into a retry.

## Independent review workflow

Review is adversarial quality control, not a summary check:

- validate the result contract;
- inspect every hand-written line in the actual diff;
- compare touched paths with scope;
- detect modified tests, weakened assertions, fabricated APIs, hardcoded
  success, swallowed errors, scope creep, and speculative abstractions;
- rerun proof after the final change;
- record each finding, disposition, reviewer identity, and reviewed revision;
- reject self-report as acceptance evidence.

For high-risk work, use a qualified reviewer from a different vendor when the
policy requires it. The human Owner resolves material disagreement.

## Calibration workflow

Only independently verified outcomes become observations:

```text
python3 -m delegation_manager observe observation.json
python3 -m delegation_manager calibrate observations.json --autonomy A1
```

`observe` validates and acknowledges one observation; it does not persist to a
database. `calibrate` expects an object with an `observations` array and returns
an assessment or proposal according to the selected autonomy level.

Use observations to update confidence, acceptance, retry, latency, cost, and
weakness evidence. Separate model failure from an ambiguous brief, missing
permission, broken environment, vendor outage, or Owner stop. Automatic
demotion may reduce exposure; promotion, autonomy increases, and permanent
gate changes require the Owner. See
[`adaptive-calibration.md`](adaptive-calibration.md).

## Optional live-evaluation workflow

The bundled live suite is preflight-only. It verifies an unexpired Owner
approval, fixture-only scope, no external writes, a positive cost ceiling,
timeout, and at least two available adapters. It sends no vendor request.

A real comparison runner must add isolated fixture copies, blinded judging,
cumulative cost stops, output redaction, normalized results, and independent
proof. Do not publish model rankings from the offline suite or from
non-comparable cohorts.
