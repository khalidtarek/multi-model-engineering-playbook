# Queue Progress

Queue ID: `<stable-id>`  
Status: `DRAFT | RUNNING | BLOCKED | COHERENCE-REVIEW | COMPLETE`  
Starting revision: `<revision>`  
Current revision: `<revision>`

## Ordered tasks

| Order | Delegation ID | Dependency | Brief version | Session ID | Terminal state | Review verdict | Accepted revision |
|---|---|---|---|---|---|---|---|
| 1 | | none | | | `pending` | | |

## Current task

- Delegation ID:
- Attempt:
- Adapter/session:
- Result path:
- Unresolved findings:
- Next action:

## Recovery check

Before resume:

- [ ] Ledger current revision matches the repository.
- [ ] Touched files match the recorded result.
- [ ] Previous accepted task is still proven.
- [ ] Delta brief carries all unresolved findings and current permissions.
- [ ] Exactly one task owns writes.

## End-of-queue coherence

After every task is independently accepted:

- [ ] Run the full repository test/build gate.
- [ ] Verify cross-task interfaces and data flow.
- [ ] Search for dead references, duplicated abstractions, and contradictory docs.
- [ ] Confirm no later task weakened an earlier test or invariant.
- [ ] Reconcile all touched files with all briefs.
- [ ] Resolve or explicitly defer every queue finding.
- [ ] Record the final reviewed revision and Owner approval.

The queue is not complete until this section passes.
