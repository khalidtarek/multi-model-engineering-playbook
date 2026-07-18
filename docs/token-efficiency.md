# Token and Context Efficiency

Efficiency means reducing irrelevant context and repeated work while preserving correctness. A smaller prompt that omits a permission boundary or proof command is not an optimization.

## Policy

### Keep durable instructions concise

Treat roughly 800 always-loaded tokens as a review trigger, not a universal hard limit. Remove repetition, move procedures into triggered skills, and link to targeted references. Codex explicitly recommends keeping repository guidance small ([Codex customization](https://learn.chatgpt.com/docs/customization/overview)).

Measure:

- tokens or words loaded every session;
- duplicated rules across layers;
- percentage of instructions relevant to the current task.

### Explore narrowly

Start with explicit file references, `rg`, or an up-to-date code graph. Read broad directories only after targeted search shows the need. [ripgrep](https://github.com/BurntSushi/ripgrep) is the portable text-search fallback. [Graphify](https://github.com/safishamsi/graphify) is an optional on-device graph-assisted exploration tool; verify graph freshness before relying on it.

Measure:

- files opened before the first relevant symbol;
- stale graph age;
- time and tokens spent on discarded exploration.

### Isolate verbose work

Run logs, large test output, documentation research, or independent subsystem mapping in isolated contexts. Require a concise evidence summary with file/line or URL citations. Claude Code documents this as a primary subagent use case, while warning that returned detail still consumes main-context tokens ([Claude Code subagents](https://code.claude.com/docs/en/sub-agents)).

### Use single-purpose sessions

Clear unrelated context. Compact when the task remains coherent, preserving:

- modified files and repository revision;
- decisions and their owners;
- exact proof commands and results;
- unresolved findings;
- current permissions, session ID, and terminal state.

Start fresh when repeated approaches fail, the summary no longer preserves critical state, or unrelated material dominates. Resume via a self-contained delta brief.

### Route models by task

Use economical models for mechanical, reversible work with strong deterministic gates. Reserve deeper reasoning for architecture, security, ambiguous requirements, cross-cutting failures, and adversarial review. Do not pin a public template to a transient model name; record the runtime-selected model in each result.

Measure quality, latency, token use, quota, review cost, and retry rate by task class. Optimize expected cost per accepted result; a cheaper first attempt is not economical if it increases review or rework. See the tested formula in [`model-routing.md`](model-routing.md).

### Focus gates, then accept broadly

During implementation, run the smallest test that gives fast behavioral feedback. At acceptance, run the full required gate. Record both. This reduces repeated suite cost without weakening the final standard.

### Encode only after benchmarking

JSON remains the result-contract source of truth because it is broadly interoperable and schema-friendly. [TOON](https://github.com/toon-format/spec) may reduce tokens for repetitive uniform structures, but gains depend on data shape, model comprehension, and conversion overhead.

Adopt a compact encoding only when a representative benchmark shows:

1. lower input tokens;
2. equal field fidelity and enum accuracy;
3. no worse review comprehension;
4. deterministic round-trip conversion to JSON;
5. meaningful savings after encoder instructions are counted.

## Efficiency scorecard

For a recurring workflow, track:

| Metric | Why |
|---|---|
| Input tokens per accepted task | Normalizes cost by useful outcome |
| Acceptance on first review | Detects under-specified briefs |
| Repeated file reads | Detects poor navigation or lost state |
| Resume prompt size | Tests delta-brief discipline |
| Proof runtime by stage | Separates focused feedback from acceptance |
| Reviewer-found defects | Prevents optimizing away correctness |
| Failed or abandoned attempts | Reveals when fresh sessions should start sooner |
