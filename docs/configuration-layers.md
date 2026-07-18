# Configuration Layers and Durable State

Reliable multi-model work needs explicit precedence, small always-loaded instructions, and a shared state surface that does not depend on one vendor's session store.

## Recommended layers

| Layer | Put here | Keep out |
|---|---|---|
| Managed/organization | Non-overridable security and compliance controls | Personal preferences |
| User/global | Cross-project style and safe tool habits | Repository commands, domain rules, secrets |
| Repository | Architecture map, governance, pinned commands, review policy | Temporary feature scope |
| Project/subtree | Local invariants, toolchain, permitted dependencies | Rules for unrelated areas |
| Task contract | Goal, scope, permissions, interfaces, failure behavior, proof | Permanent policy |
| Current instruction | Clarification or explicit Owner decision | Silent long-term overrides |

More specific instructions refine broader ones, but they do not override a higher-authority security boundary merely by being newer. When a conflict changes behavior, scope, permissions, or a public interface, stop and return it to the Owner.

Claude Code and Codex both expose layered configuration, but their scopes and merging rules differ; do not infer one tool's precedence from another's. Use their official [Claude Code settings](https://code.claude.com/docs/en/settings) and [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) when implementing an adapter.

## Durable synchronization

Use version-controlled artifacts as the cross-vendor integration surface:

1. `DELEGATION-BRIEF.md` carries the bounded request or delta.
2. `WORK-CONTRACT.md` carries frozen human-readable intent.
3. `DELEGATION-RESULT.json` carries the implementer's terminal claim.
4. The repository diff carries implementation truth.
5. Proof output carries behavioral evidence.
6. `REVIEW-LOG.md` carries findings and dispositions.
7. `QUEUE-PROGRESS.md` carries multi-task progress and the final coherence gate.
8. `HANDOFF.md` carries decisions, risks, evidence, and next action.
9. `ISSUES.md` keeps new ideas out of frozen scope.
10. `TASK-PROFILE.json` and `ROUTING-DECISION.json` preserve why a model was eligible and selected.
11. `DELEGATION-OBSERVATION.json` and calibration proposals preserve verified learning without mutating authority.

Private transcripts and session databases may help a vendor resume its own work, but they are not a stable interoperability API. Persist the session ID in the result, then persist the decisions needed to recover even if that session cannot be resumed.

## Progress-state rules

- Write state only after observing the corresponding event.
- Record the exact contract version and repository revision reviewed.
- Distinguish `reported` proof from independently `verified` proof.
- Preserve failure details; never overwrite a failed attempt with an unqualified success.
- A resumed task receives a delta brief containing only changed scope, new evidence, unresolved findings, and current proof commands.
- If recovery starts a new session, record the new session ID and its predecessor.
- Write queue and calibration state atomically under ignored `.delegation/`; stale-lock removal requires an approved recovery record.

## Routing precedence

Apply controls in this order:

1. Managed security and permanent Owner gates.
2. Repository/task permission and data boundaries.
3. Adapter availability and enforceable capabilities.
4. User bans, budgets, and autonomy ceiling.
5. Task skill thresholds and quality floor.
6. Balanced-value scoring and controlled exploration.

A cheaper or user-preferred model cannot bypass a higher layer. Temporary pins and weight changes must be auditable and must expire or remain explicitly durable.

## Configuration review triggers

Review always-loaded guidance when it exceeds roughly 800 tokens, repeats lower-level material, or contains stale commands. This is a maintenance trigger, not a universal hard cap. Codex's customization guidance likewise recommends keeping `AGENTS.md` small and using skills and MCP for other concerns ([Codex customization](https://learn.chatgpt.com/docs/customization/overview)).
