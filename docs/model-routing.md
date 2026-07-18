# Model Routing and Skill Matrix

The router assigns work from observed fitness, constraints, and effective cost—not vendor reputation or a permanent leaderboard. Model availability, capability, and pricing change; refresh catalog data from official sources before relying on it. OpenAI publishes a current [model catalog](https://developers.openai.com/api/docs/models), Anthropic exposes a [models listing API](https://platform.claude.com/docs/en/api/models/list), and Google exposes a [Gemini models API](https://ai.google.dev/api/models).

## Task profile

[`TASK-PROFILE.json`](../templates/TASK-PROFILE.json) describes:

- task class, complexity from 1–5, novelty from 0–1, and risk;
- weighted skills and any hard minimum skill;
- context, modalities, tools, data class, and permissions;
- cost, latency, token, retry, and deadline budgets;
- focused and full proof.

Supported task classes are research, planning, architecture, implementation, debugging, testing, code review, security review, documentation, and operations. Skill dimensions cover reasoning, implementation, debugging, test design, review, security, architecture, research, documentation, tool use, structured output, and long context.

## Catalog evidence

[`MODEL-CATALOG.json`](../templates/MODEL-CATALOG.json) starts every adapter disabled and every model unqualified. A qualified local entry records:

- stable vendor/product/model/adapter keys and current availability;
- context, tools, modalities, regions, data policy, and enforceable permissions;
- skill score from 0–100, confidence from 0–1, evidence, and sample count;
- limitations and known failure patterns;
- pricing source, billing mode, marginal charge, quota, tokens, latency, retries, and verification time.

An unknown skill is score 50 with confidence 0. Vendor claims may establish eligibility, but only verified local results raise comparative confidence.

## Hard filters and scoring

Apply enabled, installed, authentication, availability, context, modality, tool, data, permission, quota, minimum-skill, quality-floor, and task-budget filters before optimization.

The reference code currently applies the hard task budget to estimated
initial-run cost and uses expected accepted-result cost in scoring. A
production runner must additionally enforce the approved cumulative ceiling
across implementation, mandatory review, and retries.

The balanced-value policy weights quality 45%, expected accepted-result cost 25%, latency 15%, and reliability 15%. Its quality floors are `.70`, `.80`, `.90`, and `.95` for low through critical risk.

```text
adjusted skill = 0.5 + confidence × (raw skill − 0.5)
predicted acceptance = Beta(2,2) task history blended with global history
quality = 0.65 × predicted acceptance + 0.35 × weighted skill fit
expected accepted cost =
  (run + required review + expected retry) / max(predicted acceptance, 0.05)
```

Until a task class has 20 verified observations, blend it with global history. After scoring, break ties by quality, accepted-result cost, latency, then lexical model key. [`ROUTING-DECISION.json`](../templates/ROUTING-DECISION.json) retains every candidate and exclusion so a user can challenge the result.

## Redundancy and exploration

Use an independent, preferably different-vendor reviewer for high/critical risk, novelty at least `.70`, confidence below `.70`, leading-score difference at most `.05`, security work, or material architecture. The review model is selected for the review role; it need not satisfy an implementer-only minimum.

If the routing decision says redundancy is required but no reviewer is
available, production dispatch must stop as `blocked`. The reference decision
reports this state but does not yet enforce the stop itself.

Controlled exploration defaults to 5% of low-risk tasks. A challenger must clear the quality floor, remain within 120% of expected cost, use no confidential data, and perform no external mutation. Exploration is never a reason to weaken proof.

## Failure routing

Allow one scoped correction in the same session with a delta brief. A second model-attributable failure moves to the next qualified model. Brief, permission, environment, outage, and Owner-gate failures do not reduce skill estimates. After two qualified-model failures, stop as `blocked`.
