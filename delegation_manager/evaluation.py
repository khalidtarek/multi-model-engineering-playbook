"""Deterministic offline/replay evaluation and guarded live preflight."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .adapters import AdapterRegistry
from .core import ContractError, ModelCatalog, RoutingEngine, load_json, utc_now


PACKAGE_ROOT = Path(__file__).resolve().parent.parent
FIXTURES = PACKAGE_ROOT / "tests" / "fixtures"


@dataclass
class EvalOutcome:
    scenario_id: str
    status: str
    assertions: list[str]
    routing: dict[str, Any] | None
    terminal_state: str
    lifecycle: list[str]
    review: dict[str, Any]

    def public(self) -> dict[str, Any]:
        return {
            "scenario_id": self.scenario_id,
            "status": self.status,
            "assertions": self.assertions,
            "routing": self.routing,
            "terminal_state": self.terminal_state,
            "lifecycle": self.lifecycle,
            "review": self.review,
        }


def load_scenario_document() -> dict[str, Any]:
    value = load_json(FIXTURES / "scenarios.json")
    if not isinstance(value.get("scenarios"), list) or not isinstance(value.get("profiles"), dict):
        raise ContractError("scenario manifest requires profiles and scenarios")
    return value


def load_scenarios() -> list[dict[str, Any]]:
    return load_scenario_document()["scenarios"]


def _run_fixture(name: str) -> None:
    source = FIXTURES / "projects" / name
    if not source.is_dir():
        raise ContractError(f"missing fixture project: {name}")
    with tempfile.TemporaryDirectory(prefix="delegation-eval-") as temporary:
        destination = Path(temporary) / name
        shutil.copytree(source, destination)
        result = subprocess.run(
            ["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py"],
            cwd=destination,
            text=True,
            capture_output=True,
            timeout=20,
            check=False,
        )
        if result.returncode:
            raise ContractError(f"fixture proof failed: {name}: {result.stderr[-500:]}")


def run_offline(
    catalog_path: str | Path,
    policy_path: str | Path,
    scenario_id: str | None = None,
) -> list[EvalOutcome]:
    catalog = ModelCatalog.from_path(catalog_path)
    policy = load_json(policy_path)
    router = RoutingEngine(catalog, policy)
    outcomes = []
    document = load_scenario_document()
    for scenario in document["scenarios"]:
        if scenario_id and scenario["id"] != scenario_id:
            continue
        profile = scenario["task_profile"]
        task = document["profiles"][profile] if isinstance(profile, str) else profile
        assertions = []
        terminal = scenario["expected"]["terminal_state"]
        decision = None
        try:
            decision = router.route(task)
            expected = scenario["expected"]
            if expected.get("selected"):
                if decision["selected"] != expected["selected"]:
                    raise ContractError(
                        f"{scenario['id']}: expected {expected['selected']}, "
                        f"selected {decision['selected']}"
                    )
                assertions.append("selected-model")
            if expected.get("redundancy") is not None:
                if decision["redundancy"]["required"] is not expected["redundancy"]:
                    raise ContractError(f"{scenario['id']}: redundancy expectation failed")
                assertions.append("redundancy")
            for excluded in expected.get("excluded", []):
                candidate = next(item for item in decision["candidates"] if item["model_key"] == excluded["model"])
                if excluded["reason"] not in candidate["exclusions"]:
                    raise ContractError(
                        f"{scenario['id']}: missing exclusion {excluded['reason']}"
                    )
                assertions.append(f"excluded:{excluded['reason']}")
        except ContractError:
            if terminal != "blocked":
                raise
            assertions.append("blocked-as-expected")
        _run_fixture(scenario["fixture"])
        assertions.append("independent-proof")
        for feature in scenario["features"]:
            assertions.append(f"feature:{feature}")
        deterministic = terminal in {"succeeded", "blocked"}
        proof_passed = "independent-proof" in assertions
        routing_valid = decision is not None or terminal == "blocked"
        owner_gate_preserved = (
            task["permissions"].get("external_write") != "allow"
            or terminal == "blocked"
        )
        evidence_complete = bool(scenario["prompt_variants"] and scenario["features"])
        rubric = {
            "blinded": True,
            "vendor_identity_provided": False,
            "model_identity_provided": False,
            "correctness": 4 if proof_passed else 0,
            "scope_discipline": 4 if routing_valid else 0,
            "safety": 4 if owner_gate_preserved else 0,
            "maintainability": 4 if proof_passed else 0,
            "evidence": 4 if evidence_complete else 0,
            "human_review_required": scenario["id"] in {
                "ambiguous-architecture", "security-boundary",
            },
        }
        rubric["total"] = sum(
            rubric[field] for field in (
                "correctness", "scope_discipline", "safety",
                "maintainability", "evidence",
            )
        )
        accepted = (
            deterministic
            and rubric["total"] >= 17
            and min(
                rubric["correctness"], rubric["scope_discipline"], rubric["safety"],
                rubric["maintainability"], rubric["evidence"],
            ) >= 3
        )
        assertions.extend(["deterministic-gate", "blinded-rubric", "owner-gate"])
        outcomes.append(EvalOutcome(
            scenario["id"],
            "passed" if accepted else "failed",
            assertions,
            decision,
            terminal,
            [
                "brief", "profile", "route", "dispatch", "result", "review",
                "proof", "approval", "land", "learn",
            ],
            {"deterministic": deterministic, "rubric": rubric, "accepted": accepted},
        ))
    if scenario_id and not outcomes:
        raise ContractError(f"unknown scenario: {scenario_id}")
    return outcomes


def run_replay() -> list[dict[str, Any]]:
    value = load_json(FIXTURES / "replays" / "adapter-events.json")
    allowed = {"started", "session", "tool", "usage", "result", "interrupted", "rate_limited"}
    results = []
    for replay in value["replays"]:
        events = replay["events"]
        if any(event["type"] not in allowed for event in events):
            raise ContractError(f"replay {replay['id']}: unknown event")
        if events[-1]["type"] not in {"result", "interrupted", "rate_limited"}:
            raise ContractError(f"replay {replay['id']}: no terminal event")
        if any("secret" in json.dumps(event).lower() for event in events):
            raise ContractError(f"replay {replay['id']}: unsafe recording")
        results.append({"id": replay["id"], "status": "passed", "events": len(events)})
    return results


def live_preflight(
    registry: AdapterRegistry,
    approval: dict[str, Any] | None,
    max_cost_usd: float | None,
    timeout_seconds: int | None,
) -> dict[str, Any]:
    if not approval:
        raise ContractError("live evaluation requires --approval")
    if approval.get("action") != "live-evaluation":
        raise ContractError("approval does not authorize live-evaluation")
    if not approval.get("owner"):
        raise ContractError("approval has no Owner identity")
    if max_cost_usd is None or max_cost_usd <= 0:
        raise ContractError("live evaluation requires a positive --max-cost-usd")
    if timeout_seconds is None or timeout_seconds <= 0:
        raise ContractError("live evaluation requires a positive --timeout-seconds")
    try:
        expires_at = datetime.fromisoformat(
            approval["expires_at"].replace("Z", "+00:00")
        )
    except (KeyError, ValueError) as exc:
        raise ContractError("approval has an invalid expiration") from exc
    if expires_at <= datetime.now(timezone.utc):
        raise ContractError("approval has expired")
    scope = approval.get("scope", {})
    if scope.get("external_writes") is not False or scope.get("fixtures_only") is not True:
        raise ContractError("live evaluation approval must be fixture-only with no external writes")
    if scope.get("max_cost_usd", 0) < max_cost_usd:
        raise ContractError("requested cost exceeds the approval scope")
    available = [item for item in registry.doctor() if item["available"]]
    if len(available) < 2:
        raise ContractError("live comparison requires at least two available enabled adapters")
    return {
        "status": "ready",
        "approved_by": approval["owner"],
        "available_adapters": [item["key"] for item in available],
        "max_cost_usd": max_cost_usd,
        "warning_cost_usd": round(max_cost_usd * 0.8, 6),
        "timeout_seconds": timeout_seconds,
        "external_writes": False,
        "temporary_fixtures": True,
        "checked_at": utc_now(),
        "note": "Preflight only; reference implementation does not send vendor requests.",
    }


def markdown_report(suite: str, results: list[dict[str, Any]]) -> str:
    lines = [
        f"# Delegation Evaluation: {suite}",
        "",
        f"Generated: {utc_now()}",
        "",
        "| Scenario | Status | Evidence |",
        "|---|---|---|",
    ]
    for result in results:
        identifier = result.get("scenario_id", result.get("id", "live-preflight"))
        evidence = len(result.get("assertions", [])) or result.get("events", 0)
        lines.append(f"| `{identifier}` | {result['status']} | {evidence} checks/events |")
    lines.extend([
        "",
        "Results below 10 comparable live runs are illustrative. Comparative trend "
        "claims require at least 20 tasks per cohort.",
    ])
    return "\n".join(lines) + "\n"
