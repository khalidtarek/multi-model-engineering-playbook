# Interoperability: Local Delegation, MCP, and A2A

“Agent integration” describes three different architectures. Choosing the wrong one creates unnecessary infrastructure or false security assumptions.

| Architecture | Boundary | Unit exchanged | Authority lives with |
|---|---|---|---|
| Local repository delegation | Processes sharing or isolating a checkout | Brief, diff, result, proof | Repository workflow and Owner |
| MCP tool/context integration | Host ↔ client ↔ server session | Tools, resources, prompts, sampling | Host consent and security policy |
| A2A remote-agent interoperability | Independent network agents | Agent Card, message, task, status, artifact | Each agent/service plus caller authorization |

## Local repository delegation

Use local delegation when an implementer must inspect or edit a repository. The integration contract is the file set in this playbook. Git state and independent proof are the evidence surface.

No network protocol is required. The important properties are one write owner, bounded permissions, stable session identity, a structured terminal result, and Owner-gated landing.

## MCP

MCP connects an AI host to external context and tools. Its architecture gives the host responsibility for client lifecycle, connection permissions, consent, authorization, context aggregation, and isolation. Each client maintains a one-to-one server connection and negotiates capabilities during initialization ([MCP architecture](https://modelcontextprotocol.io/specification/2025-06-18/architecture)).

MCP does not by itself:

- assign Visionary, Integrator, Reviewer, or Owner seats;
- define a repository work contract;
- make tool output trustworthy;
- authorize a commit or external write merely because a tool exists;
- turn an MCP server into a remote engineering agent.

Expose the smallest tool and context surface needed. Apply the official [MCP security guidance](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices), especially consent, least privilege, token handling, SSRF defenses, and redirect/authorization validation.

## A2A

A2A supports discovery and communication between independent, potentially opaque remote agents. Agent Cards advertise capabilities; stateful tasks can progress through lifecycle states and return artifacts. The specification separates task messages from durable output artifacts and supports synchronous, streaming, and asynchronous patterns ([A2A repository and specification](https://github.com/a2aproject/A2A)).

Use A2A when a remote service exposes agentic expertise rather than a simple tool API. Map A2A identifiers into the delegation result:

- remote task ID → `session.remote_task_id`;
- context ID → `session.remote_context_id`;
- terminal task state → the closest playbook terminal state;
- artifacts → result evidence or touched external artifacts;
- Agent Card identity → implementer metadata.

Do not assume that a remote `completed` task means a local diff is accepted. Apply the same review, proof, and Owner approval policy to returned artifacts.

## Combining them

A local orchestrator may delegate repository work, call MCP tools for documentation or issue context, and contact a remote A2A agent for specialist analysis. The protocols remain separate:

1. The brief names which channel may be used.
2. Each channel has its own identity and permission record.
3. External content is treated as untrusted input.
4. The local reviewer validates the combined result.
5. The Owner authorizes external side effects and landing.

Google's [guide to agent protocols](https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/) summarizes the boundary succinctly: MCP connects agents to tools and data, while A2A connects agents to other agents.
