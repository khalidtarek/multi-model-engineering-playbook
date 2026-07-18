# Getting Started

This guide takes a clean checkout through offline verification and one
project-specific routing recommendation. Nothing here installs a vendor tool,
sends a vendor request, uses credentials, modifies another repository, or
creates a commit.

## Prerequisites

- Python 3.11 or later;
- Git for cloning and revision inspection;
- a POSIX-like shell for the command examples;
- no Python packages beyond the standard library for the bundled tests.

Run commands from the repository root so `python3 -m delegation_manager` can
import the local package. The repository currently has no packaging metadata
and is not published as an installable Python distribution.

## Five-minute offline start

```text
git clone <repository-url>
cd multi-model-engineering-playbook
python3 -m delegation_manager --version
python3 -m delegation_manager doctor
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval list
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

Expected behavior:

- `doctor` lists seven disabled adapters and their observed availability;
- contract validation reports eight passed contract families;
- `eval list` reports fourteen scenarios;
- the offline suite runs temporary copies of four miniature repositories;
- replay validates three sanitized terminal traces;
- no network or credential is required.

To inspect one deterministic scenario:

```text
python3 -m delegation_manager eval run \
  --suite offline \
  --scenario security-boundary
```

The test model names and costs are fictional evaluation evidence. Do not copy
them into a production catalog as vendor claims.

## Understand the first artifacts

Before routing real work, copy these templates into a project-controlled
delegation directory:

```text
mkdir -p project-delegation
cp templates/DELEGATION-BRIEF.md project-delegation/
cp templates/WORK-CONTRACT.md project-delegation/
cp templates/TASK-PROFILE.json project-delegation/
cp templates/MODEL-CATALOG.json project-delegation/
cp templates/ROUTING-POLICY.json project-delegation/
```

Adapt the files in this order:

1. Freeze goal, scope, permissions, failure behavior, and proof in the brief
   and work contract.
2. Translate the task into skills, minimums, risk, novelty, required tools,
   data class, permissions, and budgets in `TASK-PROFILE.json`.
3. Qualify locally available models in `MODEL-CATALOG.json`. Keep every
   unverified model disabled and unavailable.
4. Set organizational weights, floors, exploration, autonomy, and permanent
   gates in `ROUTING-POLICY.json`.

Validate the task:

```text
python3 -m delegation_manager validate \
  --kind task-profile \
  --path project-delegation/TASK-PROFILE.json
```

## First project-specific recommendation

The default catalog is intentionally disabled, so a real recommendation should
fail until at least one model is locally qualified. After adding evidence and
setting the model's `enabled`, `installed`, `authenticated`, and `available`
fields truthfully, run:

```text
python3 -m delegation_manager recommend \
  project-delegation/TASK-PROFILE.json \
  --catalog project-delegation/MODEL-CATALOG.json \
  --policy project-delegation/ROUTING-POLICY.json
```

Review the complete response:

- every candidate and exclusion reason;
- selected model and balanced-value score;
- expected accepted-result cost;
- required redundancy and reviewer availability;
- controlled-exploration status;
- human-readable explanation.

If redundancy is required but `reviewer_available` is false, stop. The
reference router reports that condition; a production dispatcher must enforce
the block.

`dispatch` is useful for testing the approval boundary:

```text
python3 -m delegation_manager dispatch \
  project-delegation/TASK-PROFILE.json \
  --catalog project-delegation/MODEL-CATALOG.json \
  --policy project-delegation/ROUTING-POLICY.json
```

It returns `dispatch_status: approval-required` and performs no vendor action.

## Next steps

- Follow [`workflows.md`](workflows.md) for single tasks, queues, recovery, and
  calibration.
- Follow [`integration-guide.md`](integration-guide.md) before using the
  playbook inside an existing project.
- Follow [`vendor-adapters.md`](vendor-adapters.md) to qualify an adapter.
- Run the release gate in [`testing.md`](testing.md) after any customization.
- Read [`security-checklist.md`](security-checklist.md) before enabling live
  execution.
