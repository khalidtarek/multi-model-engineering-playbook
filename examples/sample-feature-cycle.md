# Sample Feature Queue: Safe CSV Export

This fictional queue shows sequential dependent tasks and the mandatory whole-tree coherence check.

## Owner intent

“Let authorized users export the currently filtered task list as CSV. Do not add background jobs, storage, or dependencies.”

The Owner reserves approval for material scope, external writes, destructive actions, commit, and publication.

## Queue and shared permissions

| Order | Task | Dependency | Allowed scope |
|---|---|---|---|
| 1 | Deterministic serializer | none | export service and focused tests |
| 2 | Authorized application endpoint | accepted task 1 | controller and endpoint tests |
| 3 | Visible export action and docs | accepted task 2 | task-list UI and user docs |

Each task allows repository reads, scoped file writes, and project-pinned test commands. Network, credentials, dependency changes, destructive actions, external writes, and landing are denied. The router profiles and scores every task independently: an economical qualified model handles the mechanical serializer, a stronger implementation profile handles the authorization boundary, and a documentation/UI profile handles the final bounded task.

Only one task owns writes at a time. `QUEUE-PROGRESS.md` records the accepted revision before the next task starts.

## Task 1: serializer

The brief requires RFC-compatible quoting, Unicode, stable column order, and neutralization of cells beginning with spreadsheet formula prefixes. Empty input produces headers only.

The implementer reports a failed first proof because a quoting assertion exposed inconsistent newline handling. The result preserves the failure details. A delta brief keeps scope unchanged and resumes the explicit session.

The second result reports two touched files and passing focused proof. The Reviewer reads the diff, confirms old assertions were not weakened, checks that output is data-driven rather than hardcoded, and independently reruns the serializer tests.

`VERDICT: SHIP`

The Owner approves this task's exact revision for use as the next task's baseline.

## Task 2: endpoint

The frozen brief requires existing authorization, visible filter order, the accepted serializer interface, and the application's existing structured error behavior. It forbids database and schema changes.

Review discovers a swallowed authorization error:

`[FIX] broad exception handling converts denial into an empty successful export -> preserve the existing authorization error and test it.`

The implementer fixes only that issue. Focused endpoint proof and the full current suite pass independently.

`VERDICT: SHIP`

## Task 3: UI and documentation

The frozen brief adds one visible Export action, preserves current sort/filter state, and documents the download. It forbids a new client state layer.

Review rejects a speculative export manager abstraction and asks for direct use of the existing request utility. The corrected diff passes UI proof and accessibility checks.

`VERDICT: SHIP`

## End-of-queue coherence

Individual acceptance is not queue acceptance. The Reviewer now evaluates the combined tree:

- runs the full application test and build gate;
- traces UI filter/sort state through the endpoint into serializer output;
- verifies authorization remains on the action path;
- searches for duplicate serializers, dead references, and contradictory documentation;
- confirms later tasks did not weaken Task 1 or Task 2 tests;
- reconciles all touched files with all three briefs;
- resolves or explicitly defers every queue finding.

The combined gate passes. `QUEUE-PROGRESS.md` records the final reviewed revision and:

`VERDICT: SHIP`

## Owner approval and handoff

The Owner approves the exact coherent diff for commit. Deployment and publication remain separate unapproved actions.

The handoff records the three session lineages, accepted decisions, focused and full proof, permission guarantees, final revision, deferred large-export streaming idea, and the next owner action.

Verified observations are recorded only after the coherence gate. Queue-level acceptance is not retroactively assigned to an individually failed attempt, and any autonomy change remains an Owner-approved calibration proposal.
