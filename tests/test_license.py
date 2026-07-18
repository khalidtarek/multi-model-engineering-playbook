import hashlib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANONICAL_AGPL3_SHA256 = (
    "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0"
)


class LicenseTest(unittest.TestCase):
    def test_license_is_canonical_unmodified_agpl3(self):
        content = (ROOT / "LICENSE").read_bytes()
        self.assertEqual(hashlib.sha256(content).hexdigest(), CANONICAL_AGPL3_SHA256)
        self.assertIn(b"GNU AFFERO GENERAL PUBLIC LICENSE", content)
        self.assertIn(b"13. Remote Network Interaction", content)

    def test_public_documents_declare_agpl3_only(self):
        for filename in ("README.md", "CONTRIBUTING.md"):
            with self.subTest(filename=filename):
                text = (ROOT / filename).read_text(encoding="utf-8")
                self.assertIn("AGPL-3.0-only", text)

    def test_contribution_summary_does_not_claim_mandatory_upstream_pull_request(self):
        text = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn("does not", text)
        self.assertIn("require a pull request", text)


if __name__ == "__main__":
    unittest.main()
