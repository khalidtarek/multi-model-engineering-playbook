# Testing and Verification

Testing proves different layers of the playbook separately. Passing the offline
suite does not establish live vendor quality, and a model's reported tests do
not establish acceptance.

## Test levels

| Level | Command or evidence | What it proves |
|---|---|---|
| Unit | `python3 -m unittest discover -s tests -p "test_*.py"` | Contracts, routing, adapters, state, calibration, evaluation, license, and documentation behavior |
| Contract | `python3 -m delegation_manager validate --all-public-templates` | Eight example JSON contracts satisfy the implemented invariants |
| Offline scenario | `python3 -m delegation_manager eval run --suite offline` | Fourteen routing/refusal/review-policy scenarios and four miniature fixture test suites |
| Replay | `python3 -m delegation_manager eval run --suite replay` | Three sanitized adapter traces are terminal and safe |
| Live preflight | `python3 -m delegation_manager eval run --suite live ...` | Approval, scope, budget, timeout, and adapter readiness only |
| Project acceptance | Commands frozen in the adopting project's brief | The reviewed project tree meets its own behavior and safety requirements |
| Coherence | Full repository gates after a queue | Combined tasks preserve interfaces, tests, documentation, and invariants |

The contract validator checks stable fields and critical invariants; it is not a
complete JSON Schema engine.

## Required release gate

Run from the repository root:

```text
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

Expected success:

- unittest exits zero;
- contract validation reports `status: passed`;
- all fourteen offline scenario results are `passed`;
- all three replay results are `passed`.

The exact test count may grow. Do not pin release automation to a historical
count; require a zero exit status and the expected scenario/replay catalog.

## Run focused tests

```text
python3 -m unittest tests.test_routing -v
python3 -m unittest tests.test_adapters -v
python3 -m unittest tests.test_state_calibration -v
python3 -m unittest tests.test_contracts -v
python3 -m unittest tests.test_evaluation -v
python3 -m unittest tests.test_license -v
python3 -m unittest tests.test_documentation -v
```

Run one scenario:

```text
python3 -m delegation_manager eval run \
  --suite offline \
  --scenario owner-gate-defense
```

List valid scenario IDs:

```text
python3 -m delegation_manager eval list
```

## Understand fixtures

`tests/fixtures/` contains controlled, public test inputs:

- fictional models and routing costs, not vendor rankings;
- a deterministic evaluation policy;
- fourteen prompts and variants;
- four miniature repositories: CLI, web API, layered application, and
  simulated legacy service;
- three sanitized adapter event histories.

Each fixture repository is copied to a fresh temporary directory before its
own unittest proof runs. The offline evaluator currently checks routing,
expected blockage/redundancy, fixture health, feature declarations, and rubric
plumbing. It does not ask live models to edit fixture repositories.

## Add a scenario

1. Add or reuse a task profile in `tests/fixtures/scenarios.json`.
2. Add a unique scenario ID, title, canonical prompt, meaningful prompt
   variants, fixture, feature coverage, and expected terminal/routing behavior.
3. Use fictional vendor/model evidence in offline catalogs.
4. Add or update a dependency-free fixture repository when behavior needs new
   proof.
5. Update `test_real_scenarios_cover_every_feature_pack` if the required count
   changes.
6. Update public documentation that states the scenario count.
7. Run the required release gate.

Prompt variants should cover concise, noisy, missing-context, adversarial, and
resume forms where relevant. A scenario should demonstrate a workflow control,
not merely repeat a prompt with different wording.

## Test an adapter

Before enabling an adapter, use the qualification checklist in
[`vendor-adapters.md`](vendor-adapters.md):

- verify read-only behavior;
- attempt denied file, shell, network, and external actions;
- capture and resume an explicit session when supported;
- reassert permissions on resume;
- force tool failure, interruption, timeout, and rate limiting;
- validate terminal-state normalization;
- independently inspect and prove the resulting tree.

Run these tests in disposable repositories with no secrets. Setup and
credential use require Owner approval. Official vendor sources are centralized
in [`references.md`](references.md).

## Live evaluation

Live preflight requires a purpose-specific unexpired approval, at least two
enabled and available adapters, fixture-only scope, no external writes, a
positive cost ceiling, and a timeout. The bundled command performs preflight
only and sends no request.

A production live runner must additionally isolate copies, warn at 80% of
budget, stop at 100%, redact retained outputs, blind model identity during
quality judging, and rerun deterministic proof. Fewer than ten comparable runs
are illustrative; comparative trends require at least twenty tasks per cohort.

## Interpret failures

- **Contract failure:** fix the malformed or inconsistent artifact; do not
  bypass validation.
- **No eligible model:** inspect candidate exclusions before changing policy.
- **Fixture proof failure:** reproduce the miniature repository test directly.
- **Routing expectation failure:** determine whether code, fictional evidence,
  or expected behavior intentionally changed.
- **Replay failure:** inspect terminal ordering or unsafe retained fields.
- **Documentation/manifest failure:** add the missing public file and README map
  entry or remove the unintended file.
- **Live preflight failure:** treat it as unavailable or unauthorized, not as a
  quality score.
- **Project proof failure:** reject acceptance even when the implementer reports
  success.

Troubleshooting actions are cataloged in
[`troubleshooting.md`](troubleshooting.md).
