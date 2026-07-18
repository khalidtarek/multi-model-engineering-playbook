import unittest

from app import export_action


class ExportTest(unittest.TestCase):
    def test_full_flow(self):
        result = export_action(
            {"can_export": True},
            [{"name": "one", "status": "ready"}],
        )
        self.assertEqual(result["content_type"], "text/csv")
        self.assertIn("one,ready", result["body"])

    def test_authorization_stays_on_path(self):
        with self.assertRaises(PermissionError):
            export_action({"can_export": False}, [])


if __name__ == "__main__":
    unittest.main()
