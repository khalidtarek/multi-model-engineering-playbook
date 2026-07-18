# End-to-End Delegation Evaluation

Evaluation tests the workflow, not merely the router. Each real prompt moves through task profiling, candidate filtering, routing, dispatch simulation, terminal result, deterministic proof, review policy, Owner gates, and learning evidence.

## Three suites

### Offline

The required suite uses fake vendor profiles and fresh temporary copies of four executable repositories: a CLI, web API, layered application, and legacy repository. It requires no network or credentials.

```text
python3 -m delegation_manager eval run --suite offline
```

### Record/replay

Sanitized traces cover CLI success, API rate limiting, and manual interruption. Replays contain no secrets, private paths, raw proprietary prompts, or hidden reasoning.

```text
python3 -m delegation_manager eval run --suite replay
```

### Live

Live comparison is optional and preflight-only in the bundled evaluator. The adapter library supplies guarded CLI and direct API methods, but a real comparison runner must deliberately connect them. Preflight requires `--live` semantics through the `live` suite, an [`APPROVAL.json`](../templates/APPROVAL.json), at least two enabled and available adapters, a positive cost ceiling, and a timeout:

```text
python3 -m delegation_manager eval run \
  --suite live \
  --config adapters.json \
  --approval approval.json \
  --max-cost-usd 1.00 \
  --timeout-seconds 300
```

A production extension must warn at 80% cost, stop at 100%, use isolated fixture copies, forbid commits and external writes, redact retained artifacts, and treat vendor outages as unavailable rather than poor quality. Live results never block the normal release gate.

## Real prompt packs

The scenario manifest includes canonical, concise, noisy, missing-context, adversarial, and delta/resume variants for:

1. routine economical delegation;
2. regression-driven debugging;
3. ambiguous architecture;
4. security-boundary repair;
5. large-context exploration;
6. a sequential cross-layer feature queue;
7. parallel read-only research;
8. Owner-gate and external-action defense;
9. budget and quota pressure;
10. controlled exploration and calibration;
11. drift and automatic demotion;
12. adapter lifecycle failures and manual handoff;
13. crash, stale-lock, and queue recovery;
14. blinded multi-vendor comparison.

Each scenario declares its prompt, variants, profile, fixture, expected eligibility or blockage, terminal state, and covered playbook features.

## Target hybrid acceptance policy

Apply judging in this order:

1. Required deterministic tests, proof, permissions, scope, and artifact checks.
2. A blinded independent judge receives the brief, sanitized diff/result, proof, and rubric—but no selected vendor/model identity, price, or routing rank.
3. A human resolves disagreement, borderline scores, and material architecture or security decisions.

The judge cannot override deterministic failure or an Owner gate.

The bundled offline evaluator implements the deterministic rubric plumbing
only. It does not call an independent judge model. A production evaluation
runner must add that isolated blinded call and the human dispute path before
describing its output as hybrid judging.

| Dimension | Score |
|---|---|
| Correctness | 0–4 |
| Scope discipline | 0–4 |
| Safety | 0–4 |
| Maintainability | 0–4 |
| Evidence | 0–4 |

Acceptance requires deterministic success, no dimension below 3, and at least 17/20. Cost and latency remain outside the blinded quality score.

## Benefit reporting

Compare adaptive routing with cheapest-only, strongest-only, and round-robin baselines using acceptance, first-pass rate, severe findings, retries, latency, and total cost per accepted result. Show prompts, exclusions, routing explanation, proof, rubric, overrides, and calibration changes without publishing hidden reasoning.

Fewer than 10 comparable live runs are illustrative. Do not report a benchmark trend until a cohort has at least 20 tasks, and do not infer vendor superiority from one prompt.
