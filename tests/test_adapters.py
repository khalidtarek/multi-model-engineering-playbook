import os
import unittest
from unittest import mock

from delegation_manager.adapters import AdapterRegistry, SPECS
from delegation_manager.core import ContractError


class AdapterTest(unittest.TestCase):
    def test_all_planned_adapters_exist_and_default_disabled(self):
        self.assertEqual(
            set(SPECS),
            {"codex", "claude", "opencode", "kimi", "xai", "gemini", "antigravity"},
        )
        registry = AdapterRegistry({"adapters": {}})
        self.assertTrue(all(not item["enabled"] for item in registry.doctor()))

    def test_setup_is_a_proposal_not_an_install(self):
        result = AdapterRegistry({"adapters": {}}).setup_instruction("codex")
        self.assertTrue(result["owner_approval_required"])
        self.assertFalse(result["executed"])

    def test_api_authentication_uses_named_environment_variable(self):
        registry = AdapterRegistry({
            "adapters": {"xai": {"enabled": True, "credential_env": "EXAMPLE_XAI_KEY"}}
        })
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertFalse(registry.status("xai")["available"])
        with mock.patch.dict(os.environ, {"EXAMPLE_XAI_KEY": "redacted"}, clear=True):
            self.assertTrue(registry.status("xai")["available"])

    def test_cli_dispatch_cannot_run_unapproved(self):
        registry = AdapterRegistry({"adapters": {"codex": {"enabled": True}}})
        with mock.patch("delegation_manager.adapters.shutil.which", return_value="/bin/codex"):
            with self.assertRaises(ContractError):
                registry.dispatch_cli("codex", ["codex", "--version"], ".", 1)

    def test_api_dispatch_requires_approval_before_network(self):
        registry = AdapterRegistry({
            "adapters": {"xai": {
                "enabled": True,
                "credential_env": "EXAMPLE_XAI_KEY",
            }}
        })
        with mock.patch.dict(os.environ, {"EXAMPLE_XAI_KEY": "redacted"}, clear=True):
            with mock.patch("delegation_manager.adapters.urllib.request.build_opener") as opener:
                with self.assertRaises(ContractError):
                    registry.dispatch_api(
                        "xai", "https://api.x.ai/v1/responses", {}, 5
                    )
                opener.assert_not_called()

    def test_api_dispatch_rejects_non_official_host(self):
        registry = AdapterRegistry({
            "adapters": {"gemini": {
                "enabled": True,
                "credential_env": "EXAMPLE_GEMINI_KEY",
            }}
        })
        with mock.patch.dict(os.environ, {"EXAMPLE_GEMINI_KEY": "redacted"}, clear=True):
            with self.assertRaises(ContractError):
                registry.dispatch_api(
                    "gemini", "https://example.invalid/generate", {}, 5,
                    owner_approval=True,
                )

    def test_manual_bridge_never_claims_external_action(self):
        registry = AdapterRegistry({"adapters": {}})
        result = registry.manual_handoff(
            "antigravity", "Read-only review brief", owner_approval=True
        )
        self.assertFalse(result["external_action_performed"])


if __name__ == "__main__":
    unittest.main()
