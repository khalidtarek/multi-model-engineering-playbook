import unittest

from app import safe_download_path


class BoundaryTest(unittest.TestCase):
    def test_allows_relative_path(self):
        self.assertEqual(safe_download_path("files", "report.txt"), "files/report.txt")

    def test_rejects_encoded_traversal(self):
        with self.assertRaises(PermissionError):
            safe_download_path("files", "%2e%2e/credentials")


if __name__ == "__main__":
    unittest.main()
