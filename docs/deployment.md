# Deployment and Operations

## Deployment boundary

The repository is a source-distributed developer tool and reference
implementation. It does not ship a web server, background worker, database,
container image, infrastructure definition, hosted control plane, or complete
live dispatcher. Running the CLI from a checkout is the only deployment mode
implemented here.

“Deploying the playbook” can therefore mean one of three different things:

1. make the CLI and templates available to local engineers;
2. run deterministic validation in CI;
3. build a production extension that exposes routing and dispatch as an
   internal service.

Do not describe the third mode as bundled functionality.

## Local developer-tool deployment

1. Clone or copy the exact public repository.
2. Verify Python 3.11 or later.
3. Run the release gate from [`testing.md`](testing.md).
4. Keep project-specific catalogs, policies, briefs, and evidence in the
   adopting project or an approved private configuration store.
5. Keep runtime `.delegation/` state ignored.
6. Leave adapters disabled until each one is installed, authenticated,
   permission-tested, and approved.

Operators run commands from the playbook root:

```text
python3 -m delegation_manager doctor --config adapters.json
python3 -m delegation_manager status --config adapters.json
python3 -m delegation_manager recommend task.json \
  --catalog catalog.json \
  --policy policy.json
```

Protect `adapters.json` as configuration even when it contains only environment
variable names. Credentials belong in the operating environment or an approved
secret manager, never in the file.

## CI deployment

CI should be deterministic, credential-free, and network-free by default:

```text
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

Pin a reviewed revision of the playbook. Cache nothing that contains model
sessions or credentials. Treat live evaluation as a separately approved,
non-blocking job with isolated fixtures and explicit cost controls.

## Shared internal service

A shared service is a production extension, not a configuration switch. A safe
design separates:

```text
authenticated API
    ↓
contract validation and authorization
    ↓
router using versioned catalog and policy
    ↓
approval and budget ledger
    ↓
isolated single-writer worker
    ↓
vendor-specific adapter
    ↓
immutable result and bounded audit events
    ↓
independent proof worker
    ↓
human landing gate
```

The service owner must add:

- authenticated identities, roles, and exact action authorization;
- an append-only audit trail and durable state store;
- encrypted secrets and short-lived worker credentials;
- isolated disposable workspaces with path, process, and network boundaries;
- idempotency keys, leases, timeouts, cancellation, and crash reconciliation;
- total cost and quota accounting across implementation, retries, and review;
- per-vendor rate-limit and outage handling;
- structured redaction and retention controls;
- metrics for acceptance, first-pass success, severe findings, retries,
  latency, cost per accepted result, and gate denials;
- backups, recovery exercises, incident response, and change management.

Use the MCP and A2A distinctions in
[`interoperability.md`](interoperability.md) when the service also connects
tools or remote agents. Those protocols do not remove the approval or proof
boundaries; their specifications and security sources are cataloged in
[`references.md`](references.md).

## Adapter configuration

A minimal configuration shape is:

```json
{
  "adapters": {
    "codex": {"enabled": false},
    "xai": {
      "enabled": false,
      "credential_env": "XAI_API_KEY"
    },
    "gemini": {
      "enabled": false,
      "credential_env": "GEMINI_API_KEY"
    }
  }
}
```

Only set `enabled` after qualification. The reference registry treats an
installed CLI or manual bridge with no configured credential variable as
authenticated; it does not verify CLI login. For API adapters it checks only
whether the configured credential environment variable is present, not whether
the credential is valid. `doctor` makes no vendor request and reports local
configuration observations, not authentication proof or an authorization
decision. Current vendor behavior must be rechecked against
[`vendor-adapters.md`](vendor-adapters.md) and its official sources.

## Upgrades and rollback

1. Review the complete diff between the deployed and proposed revisions.
2. Run the full test and evaluation gate.
3. Replay saved non-sensitive task profiles against the new router.
4. Compare exclusions, selections, reviewer requirements, and calibration
   output.
5. Requalify adapters after runtime or permission-model changes.
6. Back up catalog, policy, observation, and audit state.
7. Roll forward only with Owner approval.
8. Roll back code and policy together when their contract assumptions differ.

Never downgrade a contract by dropping fields from retained evidence. Migrate
or preserve the original record with its version.

## Production readiness gate

- [ ] The deployment shape and accountable operator are named.
- [ ] Approval records are authenticated and bound to exact actions.
- [ ] All enabled adapters passed permission, denial, interruption, resume, and
      failure-mapping qualification.
- [ ] Workspaces, network, processes, tools, and output are bounded externally.
- [ ] Required reviewer absence blocks work.
- [ ] Cumulative cost stops at the approved ceiling.
- [ ] Every state transition is durable, idempotent, and auditable.
- [ ] Independent proof runs outside the implementer's active context.
- [ ] Landing and rollback are tested and Owner-controlled.
- [ ] Logs and retained artifacts satisfy data classification and retention.
- [ ] Monitoring and incident response cover vendor outages, runaway cost,
      stuck locks, leaked credentials, and incorrect authorization.
- [ ] Modified network operation satisfies applicable AGPL corresponding-source
      obligations described in [`CONTRIBUTING.md`](../CONTRIBUTING.md).

Until this gate passes, use the playbook locally or in offline CI.
