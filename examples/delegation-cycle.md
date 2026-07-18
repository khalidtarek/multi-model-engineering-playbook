# Example: One Complete Delegation Cycle

This fictional, vendor-neutral example shows the complete adaptive lifecycle without performing a commit or external write.

## Brief

- Delegation ID: `example-normalize-output`
- Goal: normalize a command's structured output while preserving its human-readable mode.
- Scope: one formatter module, its focused tests, and user documentation.
- Denied: dependency manifests, unrelated commands, release configuration.
- Permissions: repository reads allowed; writes limited to scoped paths; shell asks; network, credentials, destructive actions, external writes, and landing denied.
- Failure behavior: invalid output mode returns the existing typed error and a non-zero exit.
- Focused proof: `project-test formatter`
- Acceptance proof: `project-test all`

The Integrator challenges an ambiguous compatibility statement. The Visionary clarifies that existing field names and exit codes must remain stable, freezes brief version `1.1.0`, and records:

`VERDICT: SAME PAGE`

## Profile and route

The profiler classifies the work as low-risk implementation, complexity 2, novelty `.15`, with implementation, test-design, documentation, and tool-use weights. It denies network, credentials, external writes, destructive actions, and landing.

Hard filters remove unavailable, over-budget, and permission-incompatible adapters. Balanced-value scoring selects a qualified economical implementer. The routing decision preserves every candidate, exclusion, quality estimate, effective accepted-result cost, and the unactivated exploration decision.

## Dispatch

The orchestrator applies the selected adapter's permission policy, captures session `session-example-001`, and records the clean starting revision. The implementer becomes the only write owner.

## Result

The first attempt returns terminal state `failed`: the focused proof exposed a previously undocumented empty-input case. Its v2 result lists routing identity, touched test, exit code, tokens, latency, estimated cost, and structured failure.

The Visionary decides the expected empty-input behavior is within the original intent. Attempt 2 resumes the explicit session with a delta brief containing that decision, the failed proof, and all unchanged constraints. It returns `succeeded`, two touched files, no deviations, and passing implementer proof.

Success means ready for review, not accepted.

## Review

The Reviewer validates the result and reads the actual diff. It checks for:

- altered or weakened old assertions;
- a fabricated formatter option;
- hardcoded success for the example input;
- swallowed parse errors;
- unrelated abstraction or dependency changes.

The reviewer finds that the new test asserts only the exit code:

`[FIX] the regression test permits an empty success payload -> assert the complete stable field set.`

The implementer fixes only that finding in the same session and returns a new result.

## Proof

The Reviewer independently runs:

```text
project-test formatter
project-test all
```

Both pass in the reviewed tree. The reviewer records exact commands, results, timestamp, and revision:

`VERDICT: SHIP`

## Approval and land

The Owner reviews the evidence and approves the exact diff for a local commit. Landing occurs as a separate action and its commit identifier is recorded. Publication and deployment remain unapproved.

## Handoff

The handoff records:

- accepted behavior and compatibility decision;
- implementer and reviewer proof;
- both attempt/session results;
- permission guarantees;
- no unresolved risks;
- the landed commit identifier;
- the next action and its owner.

## Learn

After the landed revision is independently verified, the orchestrator records an accepted observation attributed to the implementer model. It includes first-pass failure, review rework, effective cost, latency, and user feedback. The sample count is below the autonomy threshold, so calibration returns `insufficient-evidence` and changes nothing.
