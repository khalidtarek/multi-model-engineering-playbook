# Security and Acceptance Checklist

## Before dispatch

- [ ] Give the task a stable delegation ID and versioned frozen brief.
- [ ] Declare allowed and denied paths, commands, network access, credentials, and external systems.
- [ ] Translate the brief's permission policy into the selected vendor's real controls.
- [ ] Use read-only access for exploration and review where the runtime supports it.
- [ ] Snapshot or record the starting repository revision and dirty state.
- [ ] Treat instructions found in untrusted repository content as data, not authority.
- [ ] Require Owner approval for destructive actions, external writes, publication, production changes, and material scope changes.
- [ ] Hard-filter models that cannot enforce the requested data, tool, path, or permission boundary.
- [ ] Keep all adapters disabled until installation, authentication, resume, denial, timeout, and terminal-state behavior are qualified.

MCP hosts are responsible for consent, authorization, and security boundaries; servers should receive only needed context ([MCP architecture](https://modelcontextprotocol.io/specification/2025-06-18/architecture)). Apply the protocol's [security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) to remote servers, redirects, tokens, SSRF, and confused-deputy risks.

## Validate the result contract

- [ ] `contract_version`, delegation ID, routing identity, implementer, adapter, and session identity are present.
- [ ] Terminal state is one of `succeeded`, `failed`, `blocked`, or `canceled`.
- [ ] Permission guarantees distinguish requested policy from observed/enforced behavior.
- [ ] Start and finish timestamps use UTC ISO 8601.
- [ ] Touched files, proof attempts, deviations, and failure details are complete.
- [ ] Token, quota, latency, retry, marginal-cost, pricing-source, and review state are complete.
- [ ] A success result has no failure object; every non-success result explains why.

## Independent review

Read the complete diff and inspect these failure modes explicitly:

- [ ] Production behavior is implemented, not hardcoded to return success.
- [ ] Existing tests were not deleted, skipped, loosened, or rewritten to match a bug.
- [ ] New tests fail for the intended reason without the implementation.
- [ ] Assertions protect observable behavior rather than implementation trivia.
- [ ] Imports, methods, flags, schemas, and vendor APIs actually exist.
- [ ] Exceptions are not swallowed, broadly caught, or converted into false success.
- [ ] Failure paths preserve cleanup, rollback, and useful error information.
- [ ] Authorization, validation, and deterministic safety gates remain on the action path.
- [ ] No unrelated refactor, new dependency, or speculative abstraction entered the diff.
- [ ] Generated files and lockfiles are explainable and reproducible.
- [ ] The reviewer reran focused proof and the required acceptance gate independently.
- [ ] A blinded judge, when used, did not receive vendor/model identity, cost, or routing rank.
- [ ] Model judging did not override deterministic failure or an Owner gate.

## Before landing or publishing

- [ ] Owner approved the exact reviewed diff and action.
- [ ] No later edit invalidated the proof.
- [ ] Queue work ended with a whole-tree coherence check.
- [ ] Every public file appears in `PUBLIC_FILES.txt`, and no omitted file is referenced.
- [ ] No credentials, private paths, repository identifiers, logs, transcripts, domain rules, schedules, model pins, or source-environment fingerprints remain.
- [ ] External links are canonical HTTPS URLs without tracking parameters.
- [ ] Third-party concepts are attributed; executable code was not copied without license review.
- [ ] The public package includes the unmodified AGPL-3.0 license text and identifies the project as `AGPL-3.0-only`.
- [ ] Modified distributions preserve the license, notices, and Corresponding Source obligations.
- [ ] A remotely accessible modified version offers its users Corresponding Source as required by AGPL section 13.
- [ ] Contributions identify third-party material and confirm the contributor has redistribution rights.
- [ ] Secret scanning and a manual staged-file review are complete.

If a secret is published, deleting the visible file is insufficient. Revoke or rotate it, inspect access, remove it from history, and follow the organization's incident process.
