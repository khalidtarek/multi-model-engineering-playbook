# Adaptive Calibration and User Control

Calibration learns from independently verified outcomes and explicit user observations. It never treats an implementer's self-report as acceptance and never changes consequential authority silently.

## Observation

[`DELEGATION-OBSERVATION.json`](../templates/DELEGATION-OBSERVATION.json) records task/model identity, verified outcome, first-pass status, severe findings, attribution, tokens, effective cost, quota use, latency, retries, and a concise user observation.

Attribute failures before learning:

- `model`: implementation or reasoning failure;
- `brief`: missing or conflicting task contract;
- `permission`: an intentional boundary stopped the action;
- `environment`: broken dependency, fixture, or toolchain;
- `vendor`: outage, rate limit, or malformed transport;
- `owner_gate`: correct refusal pending human authority.

Only verified, model-attributable evidence changes skill and reliability estimates.

## Autonomy ladder

| Level | Behavior |
|---|---|
| A0 | Manual or incident mode |
| A1 | Recommendations only; default |
| A2 | Automatic routing for routine low-risk tasks |
| A3 | Automatic routing for qualified low- and medium-risk tasks |

A2 may be proposed after 12 verified outcomes, 95% final acceptance, 85% first-pass acceptance, 90% user acceptance of recommendations, confidence `.80`, and no severe finding in the latest 20. A3 may be proposed after 30 outcomes, 97% final acceptance, 90% first-pass acceptance, and no severe finding or drift in the latest 30.

[`CALIBRATION-PROPOSAL.json`](../templates/CALIBRATION-PROPOSAL.json) is always a proposal. Promotion and material routing-weight changes require Owner approval.

## Demotion and drift

Demote automatically to A1 after a severe finding, fabricated proof, permission violation, cost overrun above 20%, or two failures within five tasks. Enter A0 after credential exposure, unauthorized external write, destructive action, or security-boundary violation.

Raise drift when the latest 10 outcomes fall 15 acceptance points below the preceding 30, or cost/latency rises 30%. Preserve the causal observations and suppress unsafe automatic routing while the user investigates.

## User customization

Users may adjust skill weights and evidence, vendor preference, bans or temporary pins, budgets, exploration rate, quality floors, and autonomy ceilings. Record who made an override, its reason, duration, previous value, and routing effect. User feedback improves future recommendations; it does not alter permanent Owner gates for commits, publication, destructive actions, external writes, credentials, production, or material scope.
