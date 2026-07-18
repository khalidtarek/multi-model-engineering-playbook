# References and Attributions

This catalog lists every external source that materially informed the public playbook. “License” matters when code or text might be redistributed; this project links to and adapts concepts rather than copying executable implementations. All entries were last verified **2026-07-18**.

## Project license

### GNU Affero General Public License, version 3

- Canonical URL: https://www.gnu.org/licenses/agpl-3.0.html
- Source type: official license text
- Last verified: 2026-07-18
- Informed: the repository's `AGPL-3.0-only` licensing, corresponding-source obligations, and remote-network interaction notice.
- License: the license document may be copied and distributed verbatim; changing it is not allowed.
- Caveat: the AGPL requires source availability in specified distribution and network-use circumstances. It does not require a pull request or assignment of changes to the original repository.

## Operating model and accountability

### Darren Hardy — *The Art of Delegation* supporting guide

- Canonical URL: https://darrenhardy.com/resources/insane-productivity/facilitator-guidebook.pdf
- Source type: official facilitator guide
- Last verified: 2026-07-18
- Informed: delegation as a practiced management capability, explicit expectations, follow-through, and continuous improvement.
- License: copyrighted training material; linked and paraphrased only.
- Caveat: a locally obtained timestamped video transcript informed private analysis but is not redistributed, quoted, or described as a book. This playbook independently adapts the management ideas to model routing and engineering proof.

### EOS Worldwide — Visionary vs. Integrator

- Canonical URL: https://www.eosworldwide.com/visionary-vs-integrator
- Source type: official operating-model article
- Last verified: 2026-07-18
- Informed: separation of vision, integration, and accountability.
- License: proprietary site content; linked and paraphrased only.
- Caveat: this playbook's software seats, lifecycle, and contracts are independent adaptations and are not endorsed by EOS Worldwide.

### EOS Worldwide — The 5 Rules

- Canonical URL: https://www.eosworldwide.com/the-5-rules
- Source type: official operating-model article
- Last verified: 2026-07-18
- Informed: same-page alignment, no end runs, and relationship discipline.
- License: proprietary site content; linked and paraphrased only.
- Caveat: the rules are translated into engineering gates rather than reproduced as an EOS implementation.

### EOS Worldwide — Rocket Fuel Toolkit

- Canonical URL: https://www.eosworldwide.com/rocket-fuel-toolkit
- Source type: official supporting material
- Last verified: 2026-07-18
- Informed: supporting context for the Visionary/Integrator relationship.
- License: proprietary resources; not redistributed.
- Caveat: access and contents may change.

### *Rocket Fuel* by Gino Wickman and Mark C. Winters

- Canonical URL: https://www.eosworldwide.com/rocket-fuel
- Source type: book
- Last verified: 2026-07-18
- Informed: attribution for the Visionary/Integrator inspiration.
- License: copyrighted book; no book text is reproduced.
- Caveat: this is not an official software-engineering method.

## Delegation implementation

### amElnagdy/delegate-skills

- Canonical URL: https://github.com/amElnagdy/delegate-skills
- Source type: third-party repository
- Last verified: 2026-07-18
- Informed: bounded briefs, background implementers, structured results, delta resumes, reviewer-owned verification, sequential queues, and final coherence checks.
- License: repository license controls its code; no code, including `relay.mjs`, is copied or vendored here.
- Caveat: concepts were generalized across vendors and strengthened with an independent result schema and Owner approval gate.

Relevant upstream guides:

- Brief writing: https://github.com/amElnagdy/delegate-skills/blob/main/skills/codex-delegate/references/writing-the-brief.md
- Dispatch and polling: https://github.com/amElnagdy/delegate-skills/blob/main/skills/codex-delegate/references/dispatch-and-poll.md
- Review and landing: https://github.com/amElnagdy/delegate-skills/blob/main/skills/codex-delegate/references/review-and-land.md
- Multi-task queues: https://github.com/amElnagdy/delegate-skills/blob/main/skills/codex-delegate/references/multi-task-queues.md

For each guide, the source type is third-party repository documentation, the repository license applies, and the last verification date is 2026-07-18. Each informed the matching lifecycle stage; path names may change upstream.

## OpenAI Codex

### OpenAI API model catalog and pricing

- Canonical URL: https://developers.openai.com/api/docs/models
- Source type: official API documentation
- Last verified: 2026-07-18
- Informed: runtime discovery of current model identifiers, capabilities, context, and published token pricing.
- License: OpenAI documentation terms; linked and paraphrased.
- Caveat: models and prices are volatile catalog inputs, never permanent public rankings.

### Codex customization

- Canonical URL: https://learn.chatgpt.com/docs/customization/overview
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: `AGENTS.md`, skills, MCP, subagents, and keeping project guidance small.
- License: OpenAI documentation terms; linked and paraphrased.
- Caveat: availability can vary by Codex surface.

### Codex configuration reference

- Canonical URL: https://learn.chatgpt.com/docs/config-file/config-reference
- Source type: official reference
- Last verified: 2026-07-18
- Informed: configuration, sandbox, approval, and tool surfaces.
- License: OpenAI documentation terms.
- Caveat: settings are version-sensitive; adapters must record runtime versions.

### Codex use cases

- Canonical URL: https://learn.chatgpt.com/use-cases
- Source type: official workflow examples
- Last verified: 2026-07-18
- Informed: evidence-backed development and review workflow framing.
- License: OpenAI documentation terms.
- Caveat: examples are illustrative, not a repository's acceptance policy.

### Codex skills

- Canonical URL: https://learn.chatgpt.com/docs/build-skills
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: progressive disclosure and reusable workflow packaging.
- License: OpenAI documentation terms.
- Caveat: installed skills remain a supply-chain and permission decision.

### Codex hooks

- Canonical URL: https://learn.chatgpt.com/docs/hooks
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: deterministic lifecycle integration.
- License: OpenAI documentation terms.
- Caveat: hook events and supported surfaces may evolve.

### Codex sandboxing

- Canonical URL: https://learn.chatgpt.com/docs/sandboxing
- Source type: official security documentation
- Last verified: 2026-07-18
- Informed: explicit sandbox and network boundaries in the Codex adapter.
- License: OpenAI documentation terms.
- Caveat: sandbox semantics are platform-specific and must not be generalized to other vendors.

### Codex non-interactive mode

- Canonical URL: https://learn.chatgpt.com/docs/non-interactive-mode
- Source type: official CLI documentation
- Last verified: 2026-07-18
- Informed: automation, structured event capture, and terminal result normalization.
- License: OpenAI documentation terms.
- Caveat: CLI flags and resume behavior must be verified for the installed version.

## Anthropic Claude Code

### Anthropic models listing API

- Canonical URL: https://platform.claude.com/docs/en/api/models/list
- Source type: official API reference
- Last verified: 2026-07-18
- Informed: runtime model discovery and stable model metadata.
- License: Anthropic documentation terms.
- Caveat: API model availability does not establish Claude Code permissions, local tools, or comparative skill.

### Claude Code best practices

- Canonical URL: https://code.claude.com/docs/en/best-practices
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: explore/plan/implement separation, concise instructions, context management, adversarial review, and verification.
- License: Anthropic documentation terms.
- Caveat: recommendations supplement rather than replace repository policy.

### Claude Code skills

- Canonical URL: https://code.claude.com/docs/en/skills
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: reusable workflow structure and progressive loading.
- License: Anthropic documentation terms.
- Caveat: skill discovery and scope are product-specific.

### Claude Code subagents

- Canonical URL: https://code.claude.com/docs/en/sub-agents
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: isolated contexts, delegation selection, chaining, resume/context behavior, and token costs.
- License: Anthropic documentation terms.
- Caveat: isolated workers still need self-contained briefs and concise result summaries.

### Claude Code hooks

- Canonical URL: https://code.claude.com/docs/en/hooks
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: deterministic lifecycle enforcement.
- License: Anthropic documentation terms.
- Caveat: hook security depends on event semantics and script behavior.

### Claude Code settings and permissions

- Canonical URLs: https://code.claude.com/docs/en/settings and https://code.claude.com/docs/en/permissions
- Source type: official configuration and security documentation
- Last verified: 2026-07-18
- Informed: managed, user, project, and local scopes; permission modes; sandbox distinction.
- License: Anthropic documentation terms.
- Caveat: permission rules merge differently from ordinary settings and differently from other vendors.

### Claude Code costs

- Canonical URL: https://code.claude.com/docs/en/costs
- Source type: official documentation
- Last verified: 2026-07-18
- Informed: compaction, context management, and isolating verbose output.
- License: Anthropic documentation terms.
- Caveat: pricing and automatic behavior can change.

## Other vendor adapters

### Google Gemini models API

- Canonical URL: https://ai.google.dev/api/models
- Source type: official API reference
- Last verified: 2026-07-18
- Informed: programmatic model listing, supported generation methods, and token limits for the direct Gemini adapter.
- License: page content CC BY 4.0 and samples Apache-2.0 where stated; no code copied.
- Caveat: availability and preview status change; query the current API before dispatch.

### Gemini Developer API pricing

- Canonical URL: https://ai.google.dev/gemini-api/docs/pricing
- Source type: official pricing documentation
- Last verified: 2026-07-18
- Informed: current tier, token, caching, tool, and agent cost inputs.
- License: Google documentation terms; linked and paraphrased.
- Caveat: price, quota, tier, and regional terms are volatile and must be timestamped in the local catalog.

### OpenCode documentation

- Canonical URLs: https://opencode.ai/docs/permissions/, https://opencode.ai/docs/cli/, and https://opencode.ai/docs/server/
- Source type: official project documentation
- Last verified: 2026-07-18
- Informed: `allow`/`ask`/`deny` permission rules, explicit sessions, continuation/forking, non-interactive runs, and headless server behavior.
- License: documentation/project license applies; no code copied.
- Caveat: defaults and deprecated configuration forms are version-sensitive.

### Google Antigravity codelabs

- Canonical URLs: https://codelabs.developers.google.com/getting-started-google-antigravity and https://codelabs.developers.google.com/getting-started-agy-ide
- Source type: official Google guides
- Last verified: 2026-07-18
- Informed: project-centric security presets, terminal/file/URL/MCP controls, plan review, and browser approval.
- License: Google documentation terms.
- Caveat: the guides do not establish a portable unattended resume contract, so the adapter makes no such claim.

### xAI tool documentation

- Canonical URLs: https://docs.x.ai/developers/tools/function-calling, https://docs.x.ai/developers/tools/advanced-usage, and https://docs.x.ai/developers/tools/tool-usage-details
- Source type: official API documentation
- Last verified: 2026-07-18
- Informed: distinction between server-side tools and caller-executed client tools, tool schemas, turn limits, and caller-owned local permissions.
- License: xAI documentation terms.
- Caveat: xAI API behavior is not attributed to community Grok coding CLIs; local resume and sandboxing remain adapter responsibilities.

### Kimi Code CLI documentation

- Canonical URLs: https://www.kimi.com/code/docs/en/kimi-code-cli/reference/kimi-command, https://www.kimi.com/code/docs/en/kimi-code-cli/guides/interaction, https://www.kimi.com/code/docs/en/kimi-code-cli/guides/sessions.html, https://www.kimi.com/code/docs/en/kimi-code-cli/configuration/config-files, and https://www.kimi.com/code/docs/en/kimi-code-cli/customization/hooks.html
- Source type: official Moonshot AI documentation
- Last verified: 2026-07-18
- Informed: manual/auto/YOLO permission behavior, prompt mode, explicit session resume, plan mode, permission rules, and fail-open hook caveats.
- License: documentation terms; no code copied.
- Caveat: the separate `MoonshotAI/kimi-cli` repository is being superseded by Kimi Code, so the adapter uses current Kimi Code docs.

## Interoperability and security

### Model Context Protocol architecture, revision 2025-06-18

- Canonical URL: https://modelcontextprotocol.io/specification/2025-06-18/architecture
- Source type: official specification
- Last verified: 2026-07-18
- Informed: host/client/server separation, one-to-one client/server sessions, capability negotiation, and context isolation.
- License: specification terms; linked and paraphrased.
- Caveat: MCP supplies tool/context interoperability, not engineering accountability.

### MCP security best practices

- Canonical URL: https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- Source type: official security guidance
- Last verified: 2026-07-18
- Informed: consent, least privilege, authorization, token handling, SSRF, redirect, and sandbox guidance.
- License: documentation terms.
- Caveat: implementations must also follow their deployment platform's security requirements.

### Agent2Agent Protocol

- Canonical URL: https://github.com/a2aproject/A2A
- Source type: official specification repository
- Last verified: 2026-07-18
- Informed: Agent Card discovery, task lifecycle, messages, artifacts, streaming, and cross-vendor remote-agent communication.
- License: Apache-2.0 repository at verification time; no code copied.
- Caveat: A2A task completion is not local repository acceptance.

### Google's Developer's Guide to AI Agent Protocols

- Canonical URL: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/
- Source type: official Google explanatory guide
- Last verified: 2026-07-18
- Informed: the boundary between MCP tool/data integration and A2A agent communication.
- License: Google site terms.
- Caveat: it covers additional protocols outside this playbook's scope.

## Token and repository exploration

### Graphify

- Canonical URLs: https://github.com/safishamsi/graphify and https://graphify.com/docs
- Source type: third-party repository and documentation
- Last verified: 2026-07-18
- Informed: optional on-device graph-assisted repository exploration.
- License: repository license applies; no code copied or required.
- Caveat: graphs can be stale or incomplete and never replace source inspection.

### ripgrep

- Canonical URL: https://github.com/BurntSushi/ripgrep
- Source type: third-party repository
- Last verified: 2026-07-18
- Informed: portable targeted text search.
- License: MIT and Unlicense at verification time.
- Caveat: text search complements rather than reconstructs semantic call graphs.

### TOON specification

- Canonical URL: https://github.com/toon-format/spec
- Source type: third-party specification repository
- Last verified: 2026-07-18
- Informed: optional compact encoding for repetitive structured data.
- License: repository license applies.
- Caveat: token savings and comprehension are benchmark-dependent; JSON remains authoritative.

### TOON reference implementation

- Canonical URL: https://github.com/toon-format/toon
- Source type: third-party repository
- Last verified: 2026-07-18
- Informed: availability of a reference implementation for measured round-trip experiments.
- License: repository license applies; not vendored.
- Caveat: adopting an encoder adds dependency and conversion risk.
