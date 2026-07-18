# Delegation Protocol

The protocol is an eleven-stage delegation and acceptance pipeline:

**brief → profile → route → dispatch → result → review → proof → approval → land → learn**

The lifecycle is inspired in part by the bounded delegation and queue practices documented by [`delegate-skills`](https://github.com/amElnagdy/delegate-skills). This playbook adapts the ideas into a vendor-neutral contract; it does not copy or vendor that project's relay implementation.

## 1. Brief

Create one self-contained [`DELEGATION-BRIEF.md`](../templates/DELEGATION-BRIEF.md) per task. It must contain:

- stable delegation ID and brief version;
- observable goal and success criteria;
- starting revision and known dirty state;
- paths to read, paths allowed to change, and paths denied;
- interfaces, constraints, non-goals, and required failure behavior;
- requested filesystem, shell, network, credential, and external-write permissions;
- focused proof and full acceptance proof;
- the required result-contract version.

Mark unknowns explicitly. A material ambiguity is a `blocked` outcome, not permission to redesign.

## 2. Dispatch

Before dispatch, create a [`TASK-PROFILE.json`](../templates/TASK-PROFILE.json), apply the hard filters and scoring in [`model-routing.md`](model-routing.md), and preserve the complete [`ROUTING-DECISION.json`](../templates/ROUTING-DECISION.json). A selected model is a recommendation until the current autonomy policy and Owner gates authorize dispatch.

Select the adapter whose controls can enforce or accurately represent the brief. At dispatch:

1. Translate generic permissions into vendor-specific controls.
2. Record the adapter and runtime version.
3. Capture a session ID as soon as the runtime exposes one.
4. Record the starting repository state.
5. Give the implementer exclusive ownership of the permitted diff.

If the runtime cannot enforce a requested guarantee, either add an external boundary such as a container or downgrade the guarantee in the result. Never relabel “we asked the model not to” as sandbox enforcement.

## 3. Result

Every terminal attempt writes [`DELEGATION-RESULT.json`](../templates/DELEGATION-RESULT.json), including failures. The contract is versioned independently from the brief.

Terminal states:

| State | Meaning |
|---|---|
| `succeeded` | Implementer reports the scoped work and its own proof complete |
| `failed` | Execution ended with an implementation, tool, runtime, or proof failure |
| `blocked` | A decision, permission, dependency, or material contract change is required |
| `canceled` | The Owner or orchestrator deliberately stopped the task |

`succeeded` means ready for review, not accepted or landed.

The v2 result records implementer metadata, adapter, runtime, session lineage, routing identity, requested and observed permissions, timestamps, touched files, token/quota/latency/cost usage, proof attempts, review state, deviations, and structured failure details. JSON is the interoperability source of truth. Version 1 may be read as legacy evidence, but it is not sufficient for adaptive calibration.

When `failure` is not `null`, it contains:

- `code`: stable machine-readable failure category;
- `message`: concise human-readable cause;
- `phase`: `brief`, `dispatch`, `implementation`, `proof`, or `result`;
- `retryable`: boolean based on the known cause, not optimism;
- `details`: supporting facts that do not expose secrets.

## 4. Review

The reviewer must be independent of the implementer's active context. The reviewer:

1. Validates the result schema and compares it to the brief.
2. Reads every hand-written change in the actual diff.
3. Checks touched files against allowed paths.
4. Challenges modified tests and assertions.
5. Verifies referenced APIs, schemas, flags, and dependencies.
6. Looks for hardcoded success, swallowed failures, scope creep, and speculative abstractions.
7. Records one actionable finding per line in `REVIEW-LOG.md`.

The result summary helps navigation; it does not replace the diff.

## 5. Proof

The implementer's proof is `reported`. Acceptance proof is `verified` only after the reviewer reruns the exact command in the reviewed tree.

Run focused gates during implementation. At acceptance, run the full required gate plus any integration or security checks named by the brief. A changed tree after proof invalidates the proof unless the change is demonstrably irrelevant and recorded.

## 6. Approval

The human Owner is the final authority for:

- commit creation or merge;
- publication or deployment;
- destructive actions;
- writes to remote repositories, issue trackers, production systems, or other external services;
- credential use beyond the pre-approved brief;
- any material behavior, scope, or interface change.

Approval identifies the exact reviewed revision or diff. A general “looks good” from an earlier state is not reusable.

## 7. Land

Landing is a distinct action after approval. Recheck repository state, perform only the approved action, capture its identifier, and update the handoff. The implementer does not silently commit as part of “success.”

## Delta briefs and resume

The initial brief is self-contained. A resume uses the same delegation ID, increments the attempt, and sends a short delta containing:

- previous session ID and result path;
- accepted and unresolved review findings;
- changed requirements or permissions;
- files changed since the last attempt;
- current proof commands;
- explicit instruction to preserve all unchanged constraints.

If the adapter cannot resume, start a new session and record `resume_mode: "new-session-with-delta"`. Durable files—not presumed model memory—preserve correctness.

## Sequential queues

Use [`QUEUE-PROGRESS.md`](../templates/QUEUE-PROGRESS.md) when tasks depend on one another.

1. Order tasks by dependency.
2. Dispatch exactly one write owner at a time.
3. Review, prove, approve, and record a task before the next task assumes it.
4. Persist current task, revision, session, terminal state, findings, and next action.
5. On restart, reconcile the ledger with the actual repository before resuming.
6. After the final task, run a whole-tree coherence check covering full tests, interfaces, documentation, dead references, duplicated abstractions, and unresolved queue findings.

A queue is not complete when its last item passes in isolation. It is complete when the combined tree is coherent.

## Learn

After independent proof and final disposition, write a [`DELEGATION-OBSERVATION.json`](../templates/DELEGATION-OBSERVATION.json). Attribute the outcome to the model, brief, permission, environment, vendor, or Owner gate before updating evidence. The rules in [`adaptive-calibration.md`](adaptive-calibration.md) may produce a proposal; they never silently promote autonomy or remove a permanent Owner gate.

## Failure recovery

- Preserve the failed result and logs needed for diagnosis.
- Do not reuse stale output as the result of a later attempt.
- Retry only after changing a cause: brief, permission, environment, or implementation.
- After repeated failed approaches, start a fresh context with a delta brief.
- Escalate a material contract conflict to the Owner rather than silently choosing scope.
