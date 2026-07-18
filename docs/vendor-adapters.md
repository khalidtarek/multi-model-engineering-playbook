# Permission-Aware Vendor Adapters

The delegation contract is generic; execution controls are not. Every adapter must record what the runtime actually enforced and must not borrow another vendor's sandbox vocabulary.

Product behavior changes. Verify syntax against the linked official source at adoption time and record the runtime version in every result.

## Common adapter output

Each adapter supplies:

- vendor and product name;
- adapter and runtime version;
- runtime-selected model identifier, if exposed;
- local session ID and any parent/resume ID;
- dispatch mode: interactive, non-interactive, API, or remote;
- requested permission policy;
- enforcement mechanism and observed guarantees;
- terminal state mapping;
- raw result location and normalized `DELEGATION-RESULT.json`.

## Codex

Use Codex for local repository work when its configured sandbox and approval policy match the brief.

- Repository guidance is read from layered `AGENTS.md` files.
- Configuration exposes sandbox, approval, network, and related execution controls; set them explicitly for automation rather than trusting user defaults.
- Non-interactive runs use the documented `codex exec` surface and can emit structured events.
- Resume using the explicit session/thread identity exposed by the runtime. Reassert working directory and permissions on resume because adapter flags and defaults may differ by invocation.
- `read-only` review and write-enabled implementation are separate modes. Do not equate `workspace-write` with a universal OS container or with permission to write externally.

Sources: [customization](https://learn.chatgpt.com/docs/customization/overview), [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference), [non-interactive operation](https://learn.chatgpt.com/docs/non-interactive-mode), and [sandboxing](https://learn.chatgpt.com/docs/sandboxing).

## Claude Code

Use an explicit permission mode and layered settings for each dispatch. Permission rules, sandboxing, hooks, and settings are distinct controls and do not map one-to-one to Codex.

- Capture the session identity and use explicit resume rather than assuming working-directory history.
- Reassert permission mode, working directory, allowed tools, and budget on resume.
- Use read-only exploration or review separately from write-enabled implementation.
- Treat hooks as deterministic lifecycle controls only for documented events; inspect hook failures and output.
- Keep subagents bounded and isolated, and include their returned context in cost accounting.

Sources: Claude Code [settings](https://code.claude.com/docs/en/settings), [permissions](https://code.claude.com/docs/en/permissions), [hooks](https://code.claude.com/docs/en/hooks), and [subagents](https://code.claude.com/docs/en/sub-agents).

## OpenCode

OpenCode permissions resolve actions to `allow`, `ask`, or `deny`, with granular rules for tools and command/path patterns. Set an explicit default rule and explicit exceptions; do not rely on version-dependent defaults.

- Control file mutation through the edit permission family and shell execution through bash rules.
- Treat external-directory, network-fetch, and MCP permissions separately.
- Non-interactive dispatch can use the CLI run surface; headless integration can use the local server.
- Resume with an explicit session ID when possible. `--continue` is convenient for humans but ambiguous in unattended orchestration. A continued session may also be forked where supported.
- Record the OpenCode session ID and whether the attempt continued or forked.

Sources: [permissions](https://opencode.ai/docs/permissions/), [CLI](https://opencode.ai/docs/cli/), and [server](https://opencode.ai/docs/server/).

## Google Antigravity

Antigravity is project-centric. Its security preset and project settings govern terminal commands, file access, URLs, plan review, browser activity, and which MCP tools are available.

- Select the intended project/workspace before dispatch.
- Record the selected security preset plus path, URL, terminal, browser, and MCP approvals.
- Keep implementation-plan review enabled when the brief requires a human gate.
- Artifacts and browser evidence may support review, but the reviewer still inspects the repository diff and reruns proof.
- Official introductory guidance does not establish a portable unattended resume contract equivalent to Codex or OpenCode. Record the conversation/project identity the UI exposes; if reliable programmatic resume is unavailable, start a new conversation with a delta brief.

Sources: Google's [Antigravity overview codelab](https://codelabs.developers.google.com/getting-started-google-antigravity) and [Antigravity IDE codelab](https://codelabs.developers.google.com/getting-started-agy-ide).

## Grok / xAI

This adapter targets the official xAI API, not a presumed official Grok coding CLI.

- The orchestrator owns repository access, shell execution, sandboxing, approvals, and persistence.
- xAI server-side tools execute on xAI infrastructure. Custom client-side tool calls pause and return control to the caller for execution.
- Expose local tools through strict schemas and an allowlisted dispatcher. Validate every argument before execution.
- Persist messages, tool calls, tool results, request IDs, and repository state under the delegation ID. Resume means reconstructing the required conversation/tool state in the orchestrator; do not claim a local CLI session guarantee.
- A model response or successful API request is not proof that a local edit occurred.

Sources: xAI [function calling](https://docs.x.ai/developers/tools/function-calling), [advanced tool usage](https://docs.x.ai/developers/tools/advanced-usage), and [tool-usage details](https://docs.x.ai/developers/tools/tool-usage-details).

Community Grok CLIs may add their own permissions and resume semantics. Treat each as a separate third-party adapter with its own license and threat review; do not attribute those behaviors to xAI.

## Gemini API

This adapter targets the official Gemini API. Discover current models and capabilities through the [models API](https://ai.google.dev/api/models) and refresh costs from the canonical [pricing page](https://ai.google.dev/gemini-api/docs/pricing).

- The orchestrator owns local reads, writes, commands, approvals, and persistence.
- Model/tool availability and token limits come from the current models response, not a public fixed pin.
- Expose only allowlisted local tools, validate arguments, and return bounded outputs.
- Persist request identity, messages needed for recovery, tool events, usage, and repository state.
- Treat preview availability, quota, billing tier, and deprecation as eligibility inputs.

Direct API success does not prove a local edit or satisfy repository acceptance.

## Kimi Code CLI

Kimi's manual mode auto-allows common read-only tools and asks for writes and shell execution by default. Permission rules can resolve to `allow`, `deny`, or `ask`; YOLO mode skips regular approval prompts and therefore must not be used unless an external boundary and Owner authorization make that risk acceptable.

- Use manual or explicit permission rules for reviewed local work.
- Plan mode prioritizes read-only exploration but does not make every tool read-only; shell still follows normal permission rules.
- Prompt mode is non-interactive and uses auto permission behavior. Record that behavior rather than labeling it manual approval.
- Resume a known session with its explicit session ID. Continuing the most recent working-directory session is less deterministic.
- Resuming can override the saved permission mode, so reassert and record the active mode.
- Hooks can block selected events but are documented as fail-open on errors/timeouts; they are defense in depth, not the sole high-risk boundary.

Sources: Kimi [command reference](https://www.kimi.com/code/docs/en/kimi-code-cli/reference/kimi-command), [interaction and approvals](https://www.kimi.com/code/docs/en/kimi-code-cli/guides/interaction), [sessions](https://www.kimi.com/code/docs/en/kimi-code-cli/guides/sessions.html), [configuration](https://www.kimi.com/code/docs/en/kimi-code-cli/configuration/config-files), and [hooks](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/hooks.html).

## Adapter qualification checklist

Before enabling unattended use:

- Run a read-only task and confirm no write occurs.
- Attempt a denied file write, shell command, network call, and external write.
- Confirm the session ID can be captured and resumed explicitly.
- Confirm resumed permissions match the recorded policy.
- Force a tool failure and confirm it maps to `failed`, not `succeeded`.
- Interrupt a run and confirm it maps to `canceled` or a documented recoverable state.
- Validate the normalized result and rerun repository proof independently.

All seven reference adapters—Codex, Claude Code, OpenCode, Kimi Code CLI, xAI API, Gemini API, and Antigravity—start disabled. Missing dependencies produce `unavailable`. Setup is an Owner-approved operation, not an adapter side effect.
