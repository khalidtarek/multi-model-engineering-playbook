# Work Contract

Status: `DRAFT | CHALLENGED | FROZEN | REPORTED | VERIFIED | BLOCKED`

## Identity

- Delegation ID:
- Brief version:
- Owner:
- Visionary:
- Integrator:
- Reviewer:

## Goal and success

One observable outcome and its acceptance criteria.

## Frozen scope

- Read first:
- May change:
- Must not change:
- Interfaces preserved or changed:

## Constraints, non-goals, and failure behavior

- Constraint:
- Non-goal:
- Failure condition -> required response:

## Permissions

Summarize the requested file, shell, network, credential, external-write, destructive-action, and landing policy. The selected adapter records what it can actually enforce.

## Proof

- Focused gate: `<project-pinned command>`
- Acceptance gate: `<project-pinned command>`
- Coherence gate for queues: `<project-pinned command or not applicable>`

Implementer proof is reported evidence. Only an independent rerun against the reviewed tree marks proof verified.

## Material-change rule

A material behavior, scope, permission, or interface change requires Owner approval, a new contract version, and another same-page review. The implementer stops with `blocked`; it does not redesign.

## Landing rule

Commit, merge, publication, deployment, destructive actions, and external writes are outside implementation. The Owner approves the exact verified revision before landing.
