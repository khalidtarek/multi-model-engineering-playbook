import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTest(unittest.TestCase):
    REQUIRED_GUIDES = {
        "docs/architecture.md": (
            "Repository anatomy",
            "Trust boundaries",
            "What is executable",
        ),
        "docs/getting-started.md": (
            "Prerequisites",
            "Five-minute offline start",
            "First project-specific recommendation",
        ),
        "docs/workflows.md": (
            "Single-task workflow",
            "Sequential queue workflow",
            "Failure and resume workflow",
            "Calibration workflow",
        ),
        "docs/integration-guide.md": (
            "Choose an integration shape",
            "Integrate contracts",
            "Connect a production dispatcher",
            "Integration acceptance checklist",
        ),
        "docs/deployment.md": (
            "Deployment boundary",
            "Local developer-tool deployment",
            "Shared internal service",
            "Production readiness gate",
        ),
        "docs/testing.md": (
            "Test levels",
            "Required release gate",
            "Add a scenario",
            "Interpret failures",
        ),
        "docs/troubleshooting.md": (
            "No eligible model",
            "Adapter unavailable",
            "Required reviewer unavailable",
            "Stale queue lock",
        ),
        "docs/releasing.md": (
            "Build the allowlisted repository",
            "Pre-push review",
            "Hosted verification",
            "AGPL release obligations",
        ),
    }

    def test_operational_guides_cover_required_topics(self):
        for relative, headings in self.REQUIRED_GUIDES.items():
            with self.subTest(path=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                for heading in headings:
                    self.assertIn(heading, text)

    def test_getting_started_uses_supported_commands(self):
        text = (ROOT / "docs/getting-started.md").read_text(encoding="utf-8")
        for command in (
            "python3 -m delegation_manager doctor",
            "python3 -m delegation_manager validate --all-public-templates",
            "python3 -m delegation_manager eval run --suite offline",
            "python3 -m delegation_manager recommend",
        ):
            self.assertIn(command, text)
        self.assertNotIn("pip install multi-model-engineering-playbook", text)

    def test_deployment_does_not_claim_a_bundled_service(self):
        text = (ROOT / "docs/deployment.md").read_text(encoding="utf-8")
        self.assertIn("does not ship a web server", text)
        self.assertIn("production extension", text)
        self.assertIn("does not verify CLI login", text)

    def test_release_guide_uses_manifest_as_allowlist(self):
        text = (ROOT / "docs/releasing.md").read_text(encoding="utf-8")
        self.assertIn("PUBLIC_FILES.txt", text)
        self.assertIn("exact allowlist", text)
        self.assertIn("No commit or push is performed", text)


if __name__ == "__main__":
    unittest.main()
