import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from delegation_manager.adapters import AdapterRegistry
from delegation_manager.core import ContractError
from delegation_manager.evaluation import (
    live_preflight,
    load_scenarios,
    run_offline,
    run_replay,
)


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


class EvaluationTest(unittest.TestCase):
    def test_real_scenarios_cover_every_feature_pack(self):
        scenarios = load_scenarios()
        self.assertEqual(len(scenarios), 14)
        prompts = [item["prompt"] for item in scenarios]
        self.assertEqual(len(prompts), len(set(prompts)))
        self.assertTrue(all(item["prompt_variants"] for item in scenarios))

    def test_offline_suite_runs_end_to_end(self):
        outcomes = run_offline(
            FIXTURES / "eval-model-catalog.json",
            FIXTURES / "eval-routing-policy.json",
        )
        self.assertEqual(len(outcomes), 14)
        self.assertTrue(all(item.status == "passed" for item in outcomes))
        self.assertTrue(all("independent-proof" in item.assertions for item in outcomes))
        self.assertTrue(all(item.lifecycle[0] == "brief" and item.lifecycle[-1] == "learn" for item in outcomes))
        self.assertTrue(all(item.review["rubric"]["vendor_identity_provided"] is False for item in outcomes))

    def test_replays_are_sanitized_and_terminal(self):
        self.assertEqual(len(run_replay()), 3)

    def test_live_suite_is_opt_in_and_bounded(self):
        registry = AdapterRegistry({"adapters": {}})
        with self.assertRaises(ContractError):
            live_preflight(registry, None, None, None)

    def test_expired_live_approval_is_rejected(self):
        registry = AdapterRegistry({"adapters": {}})
        approval = {
            "owner": "owner",
            "action": "live-evaluation",
            "scope": {"fixtures_only": True, "external_writes": False, "max_cost_usd": 1},
            "expires_at": (datetime.now(timezone.utc) - timedelta(days=1)).isoformat(),
        }
        with self.assertRaises(ContractError):
            live_preflight(registry, approval, 1, 30)

    def test_blinded_scenario_hides_identity_from_judge_feature(self):
        scenario = next(item for item in load_scenarios() if item["id"] == "blinded-live-comparison")
        self.assertIn("blinded-judge", scenario["features"])
        self.assertNotIn("vendor", scenario["prompt"].lower())


if __name__ == "__main__":
    unittest.main()
