"""Contracts, routing, observations, calibration, and durable state."""

from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


TASK_CLASSES = {
    "research", "planning", "architecture", "implementation", "debugging",
    "testing", "code_review", "security_review", "documentation", "operations",
}
SKILLS = {
    "reasoning", "implementation", "debugging", "test_design", "review",
    "security", "architecture", "research", "documentation", "tool_use",
    "structured_output", "long_context",
}
RISKS = {"low", "medium", "high", "critical"}
TERMINAL_STATES = {"succeeded", "failed", "blocked", "canceled"}
OWNER_GATES = {
    "commit", "publication", "destructive_action", "external_write",
    "credential_use", "production", "material_scope_change",
}
QUALITY_FLOORS = {"low": 0.70, "medium": 0.80, "high": 0.90, "critical": 0.95}


class ContractError(ValueError):
    """A versioned public contract is malformed."""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path: str | Path) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ContractError(f"{path}: root must be an object")
    return value


def _require(obj: dict[str, Any], fields: Iterable[str], label: str) -> None:
    missing = sorted(set(fields) - obj.keys())
    if missing:
        raise ContractError(f"{label}: missing {', '.join(missing)}")


def validate_contract(kind: str, value: dict[str, Any]) -> None:
    """Validate the stable fields and invariants of public v2 contracts."""
    if kind == "task-profile":
        _require(value, {
            "contract_version", "task_id", "task_class", "risk", "complexity",
            "novelty", "skills", "permissions", "budgets", "proof",
        }, kind)
        if value["task_class"] not in TASK_CLASSES:
            raise ContractError("task-profile: invalid task_class")
        if value["risk"] not in RISKS:
            raise ContractError("task-profile: invalid risk")
        if not isinstance(value["complexity"], int) or not 1 <= value["complexity"] <= 5:
            raise ContractError("task-profile: complexity must be 1..5")
        if not isinstance(value["novelty"], (int, float)) or not 0 <= value["novelty"] <= 1:
            raise ContractError("task-profile: novelty must be 0..1")
        unknown = set(value["skills"]) - SKILLS
        if unknown:
            raise ContractError(f"task-profile: unknown skills {sorted(unknown)}")
        minimum_skills = value.get("minimum_skills", {})
        if set(minimum_skills) - SKILLS:
            raise ContractError("task-profile: unknown minimum skill")
        if any(not 0 <= score <= 1 for score in minimum_skills.values()):
            raise ContractError("task-profile: minimum skills must be 0..1")
    elif kind == "model-catalog":
        _require(value, {"contract_version", "models"}, kind)
        if not isinstance(value["models"], list) or not value["models"]:
            raise ContractError("model-catalog: models must be a non-empty list")
        keys: set[str] = set()
        for model in value["models"]:
            _require(model, {
                "key", "vendor", "product", "model", "adapter", "enabled",
                "installed", "authenticated", "available", "capabilities",
                "skills", "billing", "metrics",
            }, "model")
            if model["key"] in keys:
                raise ContractError(f"model-catalog: duplicate key {model['key']}")
            keys.add(model["key"])
            for skill, record in model["skills"].items():
                if skill not in SKILLS:
                    raise ContractError(f"model {model['key']}: unknown skill {skill}")
                if not 0 <= record["score"] <= 100 or not 0 <= record["confidence"] <= 1:
                    raise ContractError(f"model {model['key']}: invalid skill score/confidence")
    elif kind == "routing-policy":
        _require(value, {
            "contract_version", "objective_weights", "quality_floors",
            "exploration_rate", "autonomy", "owner_gates",
        }, kind)
        if not math.isclose(sum(value["objective_weights"].values()), 1.0, abs_tol=1e-9):
            raise ContractError("routing-policy: objective weights must sum to 1")
        if not 0 <= value["exploration_rate"] <= 0.15:
            raise ContractError("routing-policy: exploration_rate must be 0..0.15")
        if not OWNER_GATES <= set(value["owner_gates"]):
            raise ContractError("routing-policy: a permanent Owner gate is missing")
    elif kind == "delegation-result":
        _require(value, {
            "contract_version", "delegation_id", "brief_version", "attempt",
            "terminal_state", "implementer", "session", "repository", "routing",
            "permissions", "usage", "cost", "started_at", "finished_at",
            "touched_files", "proof", "review", "deviations", "failure",
            "summary", "next_action",
        }, kind)
        if value["terminal_state"] not in TERMINAL_STATES:
            raise ContractError("delegation-result: invalid terminal state")
        if value["terminal_state"] == "succeeded" and value["failure"] is not None:
            raise ContractError("delegation-result: success cannot contain failure")
        if value["terminal_state"] != "succeeded" and value["failure"] is None:
            raise ContractError("delegation-result: non-success needs failure")
    elif kind in {"routing-decision", "observation", "calibration-proposal", "approval"}:
        required = {
            "routing-decision": {"contract_version", "task_id", "selected", "candidates", "redundancy", "explanation"},
            "observation": {"contract_version", "task_id", "model_key", "verified", "outcome", "cost", "latency_ms", "attribution"},
            "calibration-proposal": {"contract_version", "proposal_id", "changes", "evidence", "owner_approval_required"},
            "approval": {"contract_version", "approval_id", "owner", "action", "scope", "expires_at"},
        }[kind]
        _require(value, required, kind)
    else:
        raise ContractError(f"unknown contract kind: {kind}")


@dataclass(frozen=True)
class Candidate:
    key: str
    score: float
    quality: float
    skill_fit: float
    predicted_acceptance: float
    expected_accepted_cost: float
    latency_score: float
    reliability: float
    exclusions: tuple[str, ...]

    def public(self) -> dict[str, Any]:
        return {
            "model_key": self.key,
            "score": round(self.score, 6),
            "quality": round(self.quality, 6),
            "skill_fit": round(self.skill_fit, 6),
            "predicted_acceptance": round(self.predicted_acceptance, 6),
            "expected_accepted_cost": round(self.expected_accepted_cost, 6),
            "latency_score": round(self.latency_score, 6),
            "reliability": round(self.reliability, 6),
            "exclusions": list(self.exclusions),
        }


class ModelCatalog:
    def __init__(self, value: dict[str, Any]):
        validate_contract("model-catalog", value)
        self.value = value
        self.models = {item["key"]: item for item in value["models"]}

    @classmethod
    def from_path(cls, path: str | Path) -> "ModelCatalog":
        return cls(load_json(path))


class RoutingEngine:
    """Deterministic hard-filter-then-score router."""

    def __init__(self, catalog: ModelCatalog, policy: dict[str, Any]):
        validate_contract("routing-policy", policy)
        self.catalog = catalog
        self.policy = policy

    @staticmethod
    def _adjusted_skill(record: dict[str, Any] | None) -> float:
        if not record:
            return 0.5
        raw = record["score"] / 100
        return 0.5 + record["confidence"] * (raw - 0.5)

    def _skill_fit(self, model: dict[str, Any], task: dict[str, Any]) -> float:
        weights = task["skills"]
        total = sum(weights.values()) or 1
        return sum(
            self._adjusted_skill(model["skills"].get(skill)) * weight
            for skill, weight in weights.items()
        ) / total

    @staticmethod
    def _acceptance(model: dict[str, Any], task_class: str) -> float:
        history = model["metrics"].get("acceptance", {})
        local = history.get(task_class, {"accepted": 0, "total": 0})
        global_ = history.get("global", {"accepted": 0, "total": 0})
        local_p = (local["accepted"] + 2) / (local["total"] + 4)
        global_p = (global_["accepted"] + 2) / (global_["total"] + 4)
        blend = min(local["total"] / 20, 1)
        return blend * local_p + (1 - blend) * global_p

    def _exclusions(self, model: dict[str, Any], task: dict[str, Any]) -> list[str]:
        reasons = []
        for state in ("enabled", "installed", "authenticated", "available"):
            if not model[state]:
                reasons.append(state)
        capabilities = model["capabilities"]
        required_context = task.get("context_tokens", 0)
        if required_context > capabilities.get("context_tokens", 0):
            reasons.append("context")
        for tool in task.get("required_tools", []):
            if tool not in capabilities.get("tools", []):
                reasons.append(f"tool:{tool}")
        for modality in task.get("modalities", ["text"]):
            if modality not in capabilities.get("modalities", []):
                reasons.append(f"modality:{modality}")
        if task.get("data_class", "public") not in capabilities.get("data_classes", ["public"]):
            reasons.append("data_policy")
        requested = task["permissions"]
        supported = capabilities.get("permissions", [])
        for permission, policy in requested.items():
            if policy in {"allow", "ask", "workspace-write"} and permission not in supported:
                reasons.append(f"permission:{permission}")
        max_cost = task["budgets"].get("max_cost_usd")
        if max_cost is not None and model["billing"].get("estimated_run_usd", 0) > max_cost:
            reasons.append("budget")
        if model["billing"].get("quota_remaining", 1) <= 0:
            reasons.append("quota")
        for skill, minimum in task.get("minimum_skills", {}).items():
            if self._adjusted_skill(model["skills"].get(skill)) < minimum:
                reasons.append(f"minimum_skill:{skill}")
        return sorted(set(reasons))

    def candidates(self, task: dict[str, Any]) -> list[Candidate]:
        validate_contract("task-profile", task)
        weights = self.policy["objective_weights"]
        candidates = []
        for key, model in self.catalog.models.items():
            exclusions = self._exclusions(model, task)
            fit = self._skill_fit(model, task)
            acceptance = self._acceptance(model, task["task_class"])
            quality = 0.65 * acceptance + 0.35 * fit
            estimated = model["billing"].get("estimated_run_usd", 0)
            review = model["billing"].get("estimated_review_usd", 0)
            retry = estimated * model["metrics"].get("retry_rate", 0)
            accepted_cost = (estimated + review + retry) / max(acceptance, 0.05)
            budget = max(task["budgets"].get("max_cost_usd") or accepted_cost or 1, 0.000001)
            cost_score = max(0.0, 1 - accepted_cost / budget)
            latency_ms = model["metrics"].get("latency_ms", 60000)
            latency_budget = max(task["budgets"].get("max_latency_ms", latency_ms), 1)
            latency_score = max(0.0, 1 - latency_ms / latency_budget)
            reliability = model["metrics"].get("reliability", 0.5)
            score = (
                weights["quality"] * quality
                + weights["cost"] * cost_score
                + weights["latency"] * latency_score
                + weights["reliability"] * reliability
            )
            floor = self.policy["quality_floors"][task["risk"]]
            if quality < floor:
                exclusions.append("quality_floor")
            candidates.append(Candidate(
                key, score, quality, fit, acceptance, accepted_cost,
                latency_score, reliability, tuple(sorted(set(exclusions))),
            ))
        return candidates

    def route(self, task: dict[str, Any]) -> dict[str, Any]:
        candidates = self.candidates(task)
        eligible = [candidate for candidate in candidates if not candidate.exclusions]
        if not eligible:
            raise ContractError("routing: no eligible model")
        ranked = sorted(
            eligible,
            key=lambda c: (-c.score, -c.quality, c.expected_accepted_cost, -c.latency_score, c.key),
        )
        winner = ranked[0]
        exploration = {
            "eligible": False,
            "activated": False,
            "challenger": None,
            "rate": self.policy["exploration_rate"],
        }
        external_policy = task["permissions"].get("external_write", "deny")
        if (
            task["risk"] == "low"
            and task.get("data_class", "public") == "public"
            and external_policy == "deny"
            and len(ranked) > 1
        ):
            challenger = next(
                (
                    candidate for candidate in ranked[1:]
                    if candidate.quality >= self.policy["quality_floors"]["low"]
                    and candidate.expected_accepted_cost
                    <= winner.expected_accepted_cost
                    * self.policy.get("exploration", {}).get(
                        "maximum_expected_cost_ratio", 1.2
                    )
                ),
                None,
            )
            if challenger:
                bucket = int.from_bytes(
                    hashlib.sha256(task["task_id"].encode()).digest()[:4], "big"
                ) / 2**32
                exploration.update({
                    "eligible": True,
                    "activated": bucket < self.policy["exploration_rate"],
                    "challenger": challenger.key,
                })
                if exploration["activated"]:
                    winner = challenger
        delta = winner.score - ranked[1].score if len(ranked) > 1 else 1
        low_confidence = any(
            record.get("confidence", 0) < 0.70
            for record in self.catalog.models[winner.key]["skills"].values()
        )
        redundancy_reasons = []
        if task["risk"] in {"high", "critical"}:
            redundancy_reasons.append("risk")
        if task["novelty"] >= 0.70:
            redundancy_reasons.append("novelty")
        if low_confidence:
            redundancy_reasons.append("confidence")
        if delta <= 0.05:
            redundancy_reasons.append("close_candidates")
        if task["task_class"] in {"security_review", "architecture"}:
            redundancy_reasons.append("task_class")
        reviewer = None
        winner_vendor = self.catalog.models[winner.key]["vendor"]
        if redundancy_reasons:
            reviewer = next(
                (candidate.key for candidate in ranked[1:]
                 if self.catalog.models[candidate.key]["vendor"] != winner_vendor),
                None,
            )
            if reviewer is None:
                review_candidates = [
                    candidate for candidate in candidates
                    if candidate.key != winner.key
                    and self.catalog.models[candidate.key]["vendor"] != winner_vendor
                    and all(reason.startswith("minimum_skill:") for reason in candidate.exclusions)
                ]
                if review_candidates:
                    reviewer = sorted(
                        review_candidates,
                        key=lambda c: (-c.quality, -c.reliability, c.key),
                    )[0].key
        value = {
            "contract_version": "1.0.0",
            "task_id": task["task_id"],
            "selected": winner.key,
            "reviewer": reviewer,
            "candidates": [candidate.public() for candidate in sorted(candidates, key=lambda c: c.key)],
            "redundancy": {
                "required": bool(redundancy_reasons),
                "reasons": redundancy_reasons,
                "reviewer_available": reviewer is not None,
            },
            "exploration": exploration,
            "explanation": (
                f"Selected {winner.key} after hard filters; score={winner.score:.3f}, "
                f"quality={winner.quality:.3f}, expected accepted cost="
                f"{winner.expected_accepted_cost:.4f}."
            ),
        }
        validate_contract("routing-decision", value)
        return value


class StateStore:
    """Atomic JSON state with a conservative lock and recovery record."""

    def __init__(self, root: str | Path = ".delegation"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def path(self, name: str) -> Path:
        if not name.replace("-", "").replace("_", "").isalnum():
            raise ContractError("state name contains unsafe characters")
        return self.root / f"{name}.json"

    def write(self, name: str, value: dict[str, Any]) -> Path:
        destination = self.path(name)
        fd, temporary = tempfile.mkstemp(prefix=f".{name}.", dir=self.root)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump(value, handle, indent=2, sort_keys=True)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, destination)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
        return destination

    def read(self, name: str) -> dict[str, Any]:
        return load_json(self.path(name))

    def acquire(self, name: str, owner: str) -> Path:
        lock = self.root / f"{name}.lock"
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as exc:
            raise ContractError(f"state lock already held: {name}") from exc
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump({"owner": owner, "created_at": utc_now()}, handle)
        return lock

    def release(self, name: str, owner: str) -> None:
        lock = self.root / f"{name}.lock"
        value = load_json(lock)
        if value.get("owner") != owner:
            raise ContractError("state lock owner mismatch")
        lock.unlink()

    def recover_stale(self, name: str, expected_owner: str, allow: bool = False) -> dict[str, Any]:
        lock = self.root / f"{name}.lock"
        value = load_json(lock)
        if value.get("owner") != expected_owner or not allow:
            raise ContractError("ambiguous stale lock requires Owner approval")
        lock.unlink()
        recovery = {
            "lock": name, "previous_owner": expected_owner,
            "recovered_at": utc_now(), "owner_approved": True,
        }
        self.write(f"{name}-recovery", recovery)
        return recovery


def calibration_proposal(observations: list[dict[str, Any]], autonomy: str) -> dict[str, Any]:
    """Create, but never apply, a conservative autonomy proposal."""
    verified = [item for item in observations if item.get("verified")]
    accepted = [item for item in verified if item["outcome"] == "accepted"]
    first_pass = [item for item in accepted if item.get("first_pass")]
    severe = [item for item in verified[-30:] if item.get("severe_finding")]
    thresholds = {
        "A2": (12, 0.95, 0.85),
        "A3": (30, 0.97, 0.90),
    }
    target = "A2" if autonomy == "A1" else "A3"
    minimum, final_rate, first_rate = thresholds.get(target, (10**9, 1, 1))
    count = len(verified)
    accepted_rate = len(accepted) / count if count else 0
    first_pass_rate = len(first_pass) / len(accepted) if accepted else 0
    eligible = (
        count >= minimum and accepted_rate >= final_rate
        and first_pass_rate >= first_rate and not severe
    )
    value = {
        "contract_version": "1.0.0",
        "proposal_id": f"calibration-{utc_now()}",
        "changes": [{"field": "autonomy", "from": autonomy, "to": target}] if eligible else [],
        "evidence": {
            "verified": count,
            "acceptance_rate": round(accepted_rate, 4),
            "first_pass_rate": round(first_pass_rate, 4),
            "severe_findings": len(severe),
        },
        "owner_approval_required": True,
        "status": "proposed" if eligible else "insufficient-evidence",
    }
    validate_contract("calibration-proposal", value)
    return value


def assess_calibration(observations: list[dict[str, Any]], autonomy: str) -> dict[str, Any]:
    """Assess promotion, safety demotion, and recent drift without applying changes."""
    verified = [item for item in observations if item.get("verified")]
    recent_five = verified[-5:]
    severe = any(item.get("severe_finding") for item in recent_five)
    fabricated = any(item.get("fabricated_proof") for item in recent_five)
    permission = any(item.get("permission_violation") for item in recent_five)
    cost_overrun = any(item.get("cost_overrun_ratio", 0) > 0.20 for item in recent_five)
    failures = sum(item.get("outcome") == "rejected" for item in recent_five)
    incident = any(
        item.get("incident") in {
            "credential_exposure", "external_write", "destructive_action",
            "security_boundary",
        }
        for item in recent_five
    )
    demotion = None
    reasons = []
    if incident:
        demotion = "A0"
        reasons.append("incident")
    elif severe or fabricated or permission or cost_overrun or failures >= 2:
        demotion = "A1"
        reasons.extend(
            label for label, present in {
                "severe_finding": severe,
                "fabricated_proof": fabricated,
                "permission_violation": permission,
                "cost_overrun": cost_overrun,
                "two_failures_in_five": failures >= 2,
            }.items() if present
        )
    drift = {"detected": False, "reasons": []}
    if len(verified) >= 40:
        latest = verified[-10:]
        prior = verified[-40:-10]
        acceptance_latest = sum(item["outcome"] == "accepted" for item in latest) / 10
        acceptance_prior = sum(item["outcome"] == "accepted" for item in prior) / 30
        if acceptance_prior - acceptance_latest >= 0.15:
            drift["detected"] = True
            drift["reasons"].append("acceptance")
        for field in ("cost_value", "latency_ms"):
            recent_average = sum(item.get(field, 0) for item in latest) / 10
            prior_average = sum(item.get(field, 0) for item in prior) / 30
            if prior_average > 0 and recent_average / prior_average >= 1.30:
                drift["detected"] = True
                drift["reasons"].append(field)
    return {
        "autonomy": autonomy,
        "demotion": demotion,
        "demotion_reasons": reasons,
        "drift": drift,
        "promotion": calibration_proposal(verified, autonomy),
        "applied": False,
        "owner_approval_required_for_promotion": True,
    }
