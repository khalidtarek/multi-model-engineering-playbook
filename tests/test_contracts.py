import json
import unittest
from pathlib import Path

from delegation_manager.core import ContractError, validate_contract


ROOT = Path(__file__).resolve().parents[1]


class ContractTest(unittest.TestCase):
    def test_all_public_contract_examples_validate(self):
        cases = {
            "task-profile": "TASK-PROFILE.json",
            "model-catalog": "MODEL-CATALOG.json",
            "routing-policy": "ROUTING-POLICY.json",
            "routing-decision": "ROUTING-DECISION.json",
            "delegation-result": "DELEGATION-RESULT.json",
            "observation": "DELEGATION-OBSERVATION.json",
            "calibration-proposal": "CALIBRATION-PROPOSAL.json",
            "approval": "APPROVAL.json",
        }
        for kind, filename in cases.items():
            with self.subTest(kind=kind):
                value = json.loads((ROOT / "templates" / filename).read_text())
                validate_contract(kind, value)

    def test_owner_gates_cannot_be_removed(self):
        value = json.loads((ROOT / "templates" / "ROUTING-POLICY.json").read_text())
        value["owner_gates"].remove("commit")
        with self.assertRaises(ContractError):
            validate_contract("routing-policy", value)

    def test_result_self_report_is_not_acceptance(self):
        value = json.loads((ROOT / "templates" / "DELEGATION-RESULT.json").read_text())
        self.assertEqual(value["terminal_state"], "succeeded")
        self.assertEqual(value["review"]["verdict"], "pending")


if __name__ == "__main__":
    unittest.main()
