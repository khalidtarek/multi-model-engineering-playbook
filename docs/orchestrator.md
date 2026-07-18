# Reference Orchestrator

`delegation_manager` is a Python 3.11+ standard-library reference implementation. It demonstrates deterministic routing, contract validation, adapter qualification, atomic state, conservative calibration, and evaluation without requiring a framework or vendor SDK.

## Commands

```text
python3 -m delegation_manager --version
python3 -m delegation_manager doctor [--config FILE]
python3 -m delegation_manager setup --vendor VENDOR
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager validate --kind KIND --path FILE
python3 -m delegation_manager profile TASK.json
python3 -m delegation_manager recommend TASK.json [--catalog FILE] [--policy FILE]
python3 -m delegation_manager dispatch TASK.json [--catalog FILE] [--policy FILE]
python3 -m delegation_manager approve APPROVAL.json
python3 -m delegation_manager queue QUEUE.json
python3 -m delegation_manager observe OBSERVATION.json
python3 -m delegation_manager calibrate OBSERVATIONS.json --autonomy A1
python3 -m delegation_manager status [--config FILE]
python3 -m delegation_manager eval list
python3 -m delegation_manager eval run --suite offline [--scenario ID] [--catalog FILE] [--policy FILE]
python3 -m delegation_manager eval run --suite replay
python3 -m delegation_manager eval run --suite live --config FILE --approval FILE --max-cost-usd N --timeout-seconds N
python3 -m delegation_manager eval compare [--suite offline|replay]
python3 -m delegation_manager eval report RESULTS.json [--suite NAME]
```

| Command | Implemented effect |
|---|---|
| `doctor` | Reports local executable, credential-variable, enabled, and derived availability observations |
| `setup` | Returns the adapter's official setup reference; executes nothing |
| `validate` | Validates all public examples or one supported contract kind |
| `profile` | Validates and echoes one task profile |
| `recommend` | Applies filters, scores, reviewer selection, and exploration |
| `dispatch` | Produces the routing decision and stops at `approval-required` |
| `approve` | Validates and acknowledges an approval example; does not authenticate its Owner |
| `queue` | Atomically writes a JSON state object by its `queue_id`; does not execute tasks |
| `observe` | Validates and acknowledges one observation; does not persist it to a database |
| `calibrate` | Assesses an input `observations` array at autonomy A0–A3 |
| `status` | Reports version, adapters, and the runtime-state directory |
| `eval list` | Lists the fourteen prompt scenarios and covered features |
| `eval run` | Runs offline/replay evaluation or live readiness preflight |
| `eval compare` | Emits an illustrative policy/cohort descriptor, not calculated benchmark metrics |
| `eval report` | Converts a saved results array into a Markdown summary |

Commands emit JSON to standard output except `eval report`, which emits
Markdown. Guarded contract, JSON, and filesystem failures print `ERROR` to
standard error and return exit status 2.

The low-level guarded adapter methods currently receive an explicit Boolean
approval gate. That is a safe programmatic stop in the reference tests, not a
complete authorization system. A production integration must validate the
versioned approval record's Owner identity, permitted action, task and
revision, scope, budget, and expiry before calling an adapter.

## State and recovery

Runtime state belongs under ignored `.delegation/`. Writes use a temporary file, filesystem synchronization, and atomic replacement. Queue locks record an owner. Removing a stale lock requires an explicit approved recovery call and creates a recovery record; ambiguous ownership blocks.

Before resuming a queue:

1. Match the ledger revision to the actual tree.
2. Reconcile touched files and accepted task proof.
3. Carry unresolved findings and current permissions in a delta brief.
4. Confirm exactly one write owner.
5. Run whole-tree coherence proof after the final item.

## Adapter boundary

CLI adapters execute argument arrays with `shell=False`, a resolved working directory, a controlled environment, and hard timeouts. Direct API dispatch accepts only official allowlisted HTTPS hosts, injects credentials through headers, refuses redirects, bounds response bytes, and requires explicit approval. API responses do not grant repository authority; a production tool loop must retain validated caller-owned tools. Antigravity uses a structured manual bridge that never claims the external handoff occurred.

All adapters start disabled. Missing executables, authentication, or configuration produce `unavailable`, not an implicit install or a routing-quality penalty.

`doctor` does not invoke a CLI login check or validate an API credential with
its vendor. For CLI/manual adapters without a configured credential variable,
the reference registry reports `authenticated: true`; for API adapters it
reports whether the named environment variable is present. Production
qualification must independently verify actual authentication.

Vendor-specific claims and qualification caveats are sourced in the centralized [`references.md`](references.md) catalog.

## Extension points

The standard evaluation path never sends vendor requests or installs dependencies. Direct CLI/API methods exist for an approved integration, while the bundled live evaluator stops after readiness and budget preflight. A production extension must:

- implement the vendor's documented permission and resume semantics;
- validate tool names, paths, and arguments;
- limit turns, tokens, time, cost, and output;
- normalize every terminal outcome into contract v2;
- redact logs and preserve request/session identity;
- independently prove the resulting tree.
