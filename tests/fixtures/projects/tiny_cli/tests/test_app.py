import unittest

from app import normalize


class NormalizeTest(unittest.TestCase):
    def test_normalizes_without_hardcoded_payload(self):
        self.assertEqual(normalize("  sample  "), {"value": "sample", "status": "ok"})
        self.assertEqual(normalize("other"), {"value": "other", "status": "ok"})


if __name__ == "__main__":
    unittest.main()
