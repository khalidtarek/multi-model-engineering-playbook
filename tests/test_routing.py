import json
import unittest
from pathlib import Path

from delegation_manager.core import ContractError, ModelCatalog, RoutingEngine
from delegation_manager.evaluation import load_scenario_document


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


class RoutingTest(unittest.TestCase):
    def setUp(self):
        self.catalog = ModelCatalog.from_path(FIXTURES / "eval-model-catalog.json")
        self.policy = json.loads((FIXTURES / "eval-routing-policy.json").read_text())
        self.router = RoutingEngine(self.catalog, self.policy)
        self.profiles = load_scenario_document()["profiles"]

    def test_economical_model_wins_routine_task(self):
        result = self.router.route(self.profiles["routine"])
        self.assertEqual(result["selected"], "alpha/economical")
        self.assertFalse(result["redundancy"]["required"])

    def test_security_task_selects_specialist_and_reviewer(self):
        result = self.router.route(self.profiles["security"])
        self.assertEqual(result["selected"], "gamma/security-specialist")
        self.assertTrue(result["redundancy"]["required"])
        self.assertNotEqual(
            self.catalog.models[result["selected"]]["vendor"],
            self.catalog.models[result["reviewer"]]["vendor"],
        )

    def test_budget_is_a_hard_filter(self):
        result = self.router.route(self.profiles["budget"])
        excluded = {item["model_key"]: item["exclusions"] for item in result["candidates"]}
        self.assertIn("budget", excluded["beta/balanced"])
        self.assertIn("budget", excluded["gamma/security-specialist"])

    def test_owner_gated_external_write_blocks_all_candidates(self):
        with self.assertRaises(ContractError):
            self.router.route(self.profiles["blocked_external"])

    def test_routing_is_deterministic(self):
        first = self.router.route(self.profiles["standard"])
        second = self.router.route(self.profiles["standard"])
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
