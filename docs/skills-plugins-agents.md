# Instructions, Skills, Plugins, Hooks, and Agents

Choose the smallest mechanism that matches the need.

| Mechanism | Best use | Main risk |
|---|---|---|
| Prompt | One task or clarification | Important policy disappears |
| Instruction file | Durable repository convention | Becomes an always-loaded policy dump |
| Skill | Repeatable workflow or specialist knowledge | Stale or overlapping triggers |
| Plugin | Distributable bundle of related capabilities | Supply-chain and permission sprawl |
| Hook | Deterministic lifecycle check | Brittle parsing or fail-open assumptions |
| Subagent | Bounded work in an isolated context | Ownership ambiguity and context cost |
| Local delegate | Repository implementation with a result contract | Concurrent edits or false permission claims |
| MCP client/server | Controlled live tool or context access | Excessive scopes and untrusted content |
| A2A agent | Remote capability discovery and task exchange | Distributed identity and authorization |
| Runtime agent | Product behavior in deployment | Confusion with development tooling |

Codex supports project guidance, skills, MCP, and subagents as complementary customization layers ([Codex customization](https://learn.chatgpt.com/docs/customization/overview)). Claude Code subagents begin with isolated contexts unless forked, making them useful for verbose bounded research but costly when they must rediscover shared context ([Claude Code subagents](https://code.claude.com/docs/en/sub-agents)).

## Selection rules

1. Instructions state what remains true within a scope.
2. Skills describe how to perform repeatable work and load references progressively.
3. Plugins distribute capabilities; installation is a separate trust and license decision.
4. Hooks enforce only deterministic conditions. Know whether they fail open or fail closed.
5. Subagents receive a self-contained task, bounded output, permissions, and acceptance check.
6. Local delegates also receive a stable session ID and return the versioned result contract.
7. MCP exposes tools and context; it does not assign engineering accountability.
8. A2A transports remote tasks and artifacts; it does not replace local diff review.
9. Runtime agents use application-owned controls and must not inherit developer-tool authority.

## Isolation and sequencing

Use isolated contexts for high-volume research, logs, or independent subsystem analysis. Require concise evidence summaries so the main context does not absorb the raw output. Parallelize only tasks with disjoint files or isolated worktrees and explicit integration points.

Implementation tasks that build on one another belong in a sequential queue. Each task starts from the accepted state of the previous task, and the queue ends with a whole-tree coherence check. Parallel speed does not compensate for an incoherent repository.

## When not to add a mechanism

Do not create a skill for a one-line rule, a plugin for one local script, a subagent for work that shares most of the parent context, an MCP server for static documentation already in the repository, or A2A for two local processes that can exchange a file. Complexity is justified only when it reduces repeated coordination cost and remains testable.
