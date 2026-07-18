import tempfile
import unittest

from delegation_manager.core import ContractError, StateStore, assess_calibration, calibration_proposal


class StateAndCalibrationTest(unittest.TestCase):
    def test_atomic_round_trip_and_lock_ownership(self):
        with tempfile.TemporaryDirectory() as directory:
            store = StateStore(directory)
            store.write("queue", {"queue_id": "queue", "state": "running"})
            self.assertEqual(store.read("queue")["state"], "running")
            store.acquire("queue", "session-a")
            with self.assertRaises(ContractError):
                store.acquire("queue", "session-b")
            with self.assertRaises(ContractError):
                store.release("queue", "session-b")
            store.release("queue", "session-a")

    def test_stale_lock_needs_owner_approval(self):
        with tempfile.TemporaryDirectory() as directory:
            store = StateStore(directory)
            store.acquire("queue", "session-a")
            with self.assertRaises(ContractError):
                store.recover_stale("queue", "session-a")
            record = store.recover_stale("queue", "session-a", allow=True)
            self.assertTrue(record["owner_approved"])

    def test_a2_is_proposed_not_applied(self):
        observations = [
            {
                "verified": True,
                "outcome": "accepted",
                "first_pass": True,
                "severe_finding": False,
            }
            for _ in range(12)
        ]
        proposal = calibration_proposal(observations, "A1")
        self.assertEqual(proposal["status"], "proposed")
        self.assertTrue(proposal["owner_approval_required"])
        self.assertEqual(proposal["changes"][0]["to"], "A2")

    def test_severe_finding_prevents_promotion(self):
        observations = [
            {
                "verified": True,
                "outcome": "accepted",
                "first_pass": True,
                "severe_finding": index == 11,
            }
            for index in range(12)
        ]
        self.assertEqual(
            calibration_proposal(observations, "A1")["status"],
            "insufficient-evidence",
        )

    def test_incident_demotes_to_manual_mode(self):
        assessment = assess_calibration([
            {
                "verified": True,
                "outcome": "rejected",
                "incident": "external_write",
            }
        ], "A3")
        self.assertEqual(assessment["demotion"], "A0")
        self.assertFalse(assessment["applied"])

    def test_acceptance_drift_is_detected(self):
        observations = [
            {"verified": True, "outcome": "accepted", "cost_value": 1, "latency_ms": 100}
            for _ in range(30)
        ] + [
            {"verified": True, "outcome": "rejected", "cost_value": 1, "latency_ms": 100}
            for _ in range(10)
        ]
        self.assertTrue(assess_calibration(observations, "A2")["drift"]["detected"])


if __name__ == "__main__":
    unittest.main()
