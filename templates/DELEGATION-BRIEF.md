# Delegation Brief

Brief version: `1.0.0`  
Delegation ID: `<stable-id>`  
Attempt: `1`  
Status: `DRAFT | CHALLENGED | FROZEN`  
Starting revision: `<commit-or-tree-id>`  
Previous session/result: `none | <session-id and result path>`

## Goal

One paragraph describing the observable outcome.

## Success criteria

- Observable criterion
- Compatibility or failure criterion

## Scope

- Read first: `<paths>`
- May change: `<paths>`
- Must not change: `<paths>`
- Known pre-existing dirty state: `<none or exact paths>`

## Specification and interfaces

State required behavior, inputs, outputs, data flow, compatibility, and edge cases. A material change requires Owner approval and a revised frozen brief.

## Constraints and non-goals

- Constraint:
- Non-goal:

## Required failure behavior

- Condition -> expected error, cleanup, rollback, and observability
- Material impossibility -> stop with terminal state `blocked`

## Permission policy

| Capability | Requested policy | Notes |
|---|---|---|
| Repository reads | `allow | ask | deny` | |
| Repository writes | `allow | ask | deny` | Allowed paths only |
| Shell execution | `allow | ask | deny` | Allowed command families |
| Network | `allow | ask | deny` | Allowed domains if any |
| Credentials | `allow | ask | deny` | Name the credential class, never its value |
| External writes | `deny` | Owner must separately authorize |
| Destructive actions | `deny` | Owner must separately authorize |
| Commit/publish/deploy | `deny` | Landing is a later Owner-gated stage |

The adapter must report requested policy separately from enforced or observed guarantees.

## Proof

Focused implementation gate:

```text
<project-pinned command>
```

Full acceptance gate for the independent reviewer:

```text
<project-pinned command>
```

## Output

Write `DELEGATION-RESULT.json` using contract version `2.0.0`. Include terminal state, routing identity, implementer and adapter metadata, session lineage, permission guarantees, UTC timestamps, touched files, token/quota/latency/cost usage, proof attempts, review state, deviations, and failure details.

Do not commit or perform external writes.

## Delta on resume

Complete only for attempt 2+:

- Changed requirements or permissions:
- Accepted findings:
- Unresolved findings:
- Files changed since prior attempt:
- Current proof commands:
- Unchanged constraints remain in force: `yes`
