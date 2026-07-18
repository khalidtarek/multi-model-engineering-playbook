"""Command-line interface for the reference delegation manager."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from . import __version__
from .adapters import AdapterRegistry, load_adapter_config
from .core import (
    ContractError, ModelCatalog, RoutingEngine, StateStore,
    assess_calibration, load_json, validate_contract,
)
from .evaluation import live_preflight, load_scenarios, markdown_report, run_offline, run_replay


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "templates" / "MODEL-CATALOG.json"
DEFAULT_POLICY = ROOT / "templates" / "ROUTING-POLICY.json"
EVAL_CATALOG = ROOT / "tests" / "fixtures" / "eval-model-catalog.json"
EVAL_POLICY = ROOT / "tests" / "fixtures" / "eval-routing-policy.json"


def _dump(value: Any) -> None:
    print(json.dumps(value, indent=2, sort_keys=True))


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="delegation_manager")
    root.add_argument("--version", action="version", version=__version__)
    commands = root.add_subparsers(dest="command", required=True)
    doctor = commands.add_parser("doctor")
    doctor.add_argument("--config")
    setup = commands.add_parser("setup")
    setup.add_argument("--vendor", required=True)
    validate = commands.add_parser("validate")
    validate.add_argument("--kind")
    validate.add_argument("--path")
    validate.add_argument("--all-public-templates", action="store_true")
    profile = commands.add_parser("profile")
    profile.add_argument("path")
    recommend = commands.add_parser("recommend")
    recommend.add_argument("task")
    recommend.add_argument("--catalog", default=str(DEFAULT_CATALOG))
    recommend.add_argument("--policy", default=str(DEFAULT_POLICY))
    approve = commands.add_parser("approve")
    approve.add_argument("path")
    dispatch = commands.add_parser("dispatch")
    dispatch.add_argument("task")
    dispatch.add_argument("--catalog", default=str(DEFAULT_CATALOG))
    dispatch.add_argument("--policy", default=str(DEFAULT_POLICY))
    queue = commands.add_parser("queue")
    queue.add_argument("state")
    observe = commands.add_parser("observe")
    observe.add_argument("path")
    calibrate = commands.add_parser("calibrate")
    calibrate.add_argument("observations")
    calibrate.add_argument("--autonomy", default="A1", choices=["A0", "A1", "A2", "A3"])
    status = commands.add_parser("status")
    status.add_argument("--config")
    evaluation = commands.add_parser("eval")
    eval_commands = evaluation.add_subparsers(dest="eval_command", required=True)
    eval_commands.add_parser("list")
    run = eval_commands.add_parser("run")
    run.add_argument("--suite", required=True, choices=["offline", "replay", "live"])
    run.add_argument("--scenario")
    run.add_argument("--catalog", default=str(EVAL_CATALOG))
    run.add_argument("--policy", default=str(EVAL_POLICY))
    run.add_argument("--config")
    run.add_argument("--approval")
    run.add_argument("--max-cost-usd", type=float)
    run.add_argument("--timeout-seconds", type=int)
    compare = eval_commands.add_parser("compare")
    compare.add_argument("--suite", default="offline", choices=["offline", "replay"])
    report = eval_commands.add_parser("report")
    report.add_argument("results")
    report.add_argument("--suite", default="offline")
    return root


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "doctor":
            _dump(AdapterRegistry(load_adapter_config(args.config)).doctor())
        elif args.command == "setup":
            _dump(AdapterRegistry(load_adapter_config(None)).setup_instruction(args.vendor))
        elif args.command == "validate":
            if args.all_public_templates:
                checks = {
                    "task-profile": "TASK-PROFILE.json",
                    "model-catalog": "MODEL-CATALOG.json",
                    "routing-policy": "ROUTING-POLICY.json",
                    "delegation-result": "DELEGATION-RESULT.json",
                    "routing-decision": "ROUTING-DECISION.json",
                    "observation": "DELEGATION-OBSERVATION.json",
                    "calibration-proposal": "CALIBRATION-PROPOSAL.json",
                    "approval": "APPROVAL.json",
                }
                for kind, filename in checks.items():
                    validate_contract(kind, load_json(ROOT / "templates" / filename))
                _dump({"status": "passed", "contracts": sorted(checks)})
            elif args.kind and args.path:
                validate_contract(args.kind, load_json(args.path))
                _dump({"status": "passed", "kind": args.kind})
            else:
                raise ContractError("validate requires --all-public-templates or --kind and --path")
        elif args.command == "profile":
            task = load_json(args.path)
            validate_contract("task-profile", task)
            _dump(task)
        elif args.command in {"recommend", "dispatch"}:
            task = load_json(args.task)
            decision = RoutingEngine(
                ModelCatalog.from_path(args.catalog), load_json(args.policy)
            ).route(task)
            if args.command == "dispatch":
                decision["dispatch_status"] = "approval-required"
                decision["note"] = "Routing is complete; live execution requires an enabled adapter and Owner approval."
            _dump(decision)
        elif args.command == "approve":
            approval = load_json(args.path)
            validate_contract("approval", approval)
            _dump({"status": "valid", "approval_id": approval["approval_id"]})
        elif args.command == "queue":
            store = StateStore()
            state = load_json(args.state)
            path = store.write(state["queue_id"], state)
            _dump({"status": "recorded", "path": str(path)})
        elif args.command == "observe":
            observation = load_json(args.path)
            validate_contract("observation", observation)
            _dump({"status": "recorded", "verified": observation["verified"]})
        elif args.command == "calibrate":
            value = load_json(args.observations)
            _dump(assess_calibration(value["observations"], args.autonomy))
        elif args.command == "status":
            _dump({
                "version": __version__,
                "adapters": AdapterRegistry(load_adapter_config(args.config)).doctor(),
                "state_directory": str(StateStore().root),
            })
        elif args.command == "eval":
            if args.eval_command == "list":
                _dump([{"id": item["id"], "title": item["title"], "features": item["features"]} for item in load_scenarios()])
            elif args.eval_command == "run":
                if args.suite == "offline":
                    results = [item.public() for item in run_offline(args.catalog, args.policy, args.scenario)]
                elif args.suite == "replay":
                    results = run_replay()
                else:
                    approval = load_json(args.approval) if args.approval else None
                    ready = live_preflight(
                        AdapterRegistry(load_adapter_config(args.config)),
                        approval, args.max_cost_usd, args.timeout_seconds,
                    )
                    results = [{"id": "live-preflight", **ready}]
                _dump({"suite": args.suite, "status": "passed", "results": results})
            elif args.eval_command == "compare":
                results = (
                    [item.public() for item in run_offline(EVAL_CATALOG, EVAL_POLICY)]
                    if args.suite == "offline" else run_replay()
                )
                _dump({
                    "suite": args.suite,
                    "classification": "illustrative",
                    "policies": ["adaptive", "cheapest-only", "strongest-only", "round-robin"],
                    "tasks": len(results),
                    "claim_allowed": len(results) >= 20,
                })
            else:
                value = load_json(args.results)
                print(markdown_report(args.suite, value["results"]), end="")
        return 0
    except (ContractError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
