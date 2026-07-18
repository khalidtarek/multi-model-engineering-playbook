"""Permission-aware adapter specifications and guarded dispatch surfaces."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .core import ContractError


@dataclass(frozen=True)
class AdapterSpec:
    key: str
    vendor: str
    mode: str
    executable: str | None
    install_reference: str
    resume: str
    permission_note: str


SPECS = {
    "codex": AdapterSpec("codex", "OpenAI", "cli", "codex", "https://learn.chatgpt.com/docs/non-interactive-mode", "explicit session", "sandbox and approval policy"),
    "claude": AdapterSpec("claude", "Anthropic", "cli", "claude", "https://code.claude.com/docs/en/settings", "explicit session", "permission mode and settings"),
    "opencode": AdapterSpec("opencode", "OpenCode", "cli", "opencode", "https://opencode.ai/docs/cli/", "explicit session", "allow/ask/deny rules"),
    "kimi": AdapterSpec("kimi", "Moonshot AI", "cli", "kimi", "https://www.kimi.com/code/docs/en/kimi-code-cli/reference/kimi-command", "explicit session", "manual/auto rules; prompt mode differs"),
    "xai": AdapterSpec("xai", "xAI", "api", None, "https://docs.x.ai/developers/tools/function-calling", "orchestrator replay", "caller-owned tools and repository boundary"),
    "gemini": AdapterSpec("gemini", "Google", "api", None, "https://ai.google.dev/api/models", "orchestrator replay", "caller-owned tools and repository boundary"),
    "antigravity": AdapterSpec("antigravity", "Google", "manual", None, "https://codelabs.developers.google.com/getting-started-google-antigravity", "delta brief when needed", "project security preset and UI approvals"),
}

API_HOSTS = {
    "xai": {"api.x.ai"},
    "gemini": {"generativelanguage.googleapis.com"},
}


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ContractError("API adapter refuses redirects")


class AdapterRegistry:
    def __init__(self, configuration: dict[str, Any]):
        self.configuration = configuration

    def status(self, key: str) -> dict[str, Any]:
        if key not in SPECS:
            raise ContractError(f"unknown adapter: {key}")
        spec = SPECS[key]
        config = self.configuration.get("adapters", {}).get(key, {})
        installed = bool(shutil.which(spec.executable)) if spec.executable else spec.mode != "cli"
        credential = config.get("credential_env")
        authenticated = bool(os.environ.get(credential)) if credential else spec.mode in {"cli", "manual"}
        return {
            "key": key,
            "vendor": spec.vendor,
            "mode": spec.mode,
            "enabled": bool(config.get("enabled", False)),
            "installed": installed,
            "authenticated": authenticated,
            "available": bool(config.get("enabled", False) and installed and authenticated),
            "resume": spec.resume,
            "permission_note": spec.permission_note,
        }

    def doctor(self) -> list[dict[str, Any]]:
        return [self.status(key) for key in sorted(SPECS)]

    def setup_instruction(self, key: str) -> dict[str, Any]:
        spec = SPECS.get(key)
        if not spec:
            raise ContractError(f"unknown adapter: {key}")
        return {
            "adapter": key,
            "reference": spec.install_reference,
            "owner_approval_required": True,
            "executed": False,
        }

    def dispatch_cli(
        self,
        key: str,
        argv: list[str],
        cwd: str | Path,
        timeout: int,
        owner_approval: bool = False,
    ) -> subprocess.CompletedProcess[str]:
        status = self.status(key)
        if status["mode"] != "cli":
            raise ContractError("dispatch_cli only supports CLI adapters")
        if not status["available"]:
            raise ContractError(f"adapter unavailable: {key}")
        if not owner_approval:
            raise ContractError("live dispatch requires an Owner approval record")
        executable = SPECS[key].executable
        if not argv or Path(argv[0]).name != executable:
            raise ContractError("argv must begin with the registered executable")
        environment = {
            name: value for name, value in os.environ.items()
            if name in {"PATH", "HOME", "TMPDIR", "LANG", "LC_ALL"}
        }
        return subprocess.run(
            argv,
            cwd=Path(cwd).resolve(),
            env=environment,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
            shell=False,
        )

    def dispatch_api(
        self,
        key: str,
        endpoint: str,
        payload: dict[str, Any],
        timeout: int,
        owner_approval: bool = False,
        max_response_bytes: int = 2_000_000,
    ) -> dict[str, Any]:
        """Send one bounded JSON request; caller retains all local tool authority."""
        status = self.status(key)
        if status["mode"] != "api":
            raise ContractError("dispatch_api only supports API adapters")
        if not status["available"]:
            raise ContractError(f"adapter unavailable: {key}")
        if not owner_approval:
            raise ContractError("live dispatch requires an Owner approval record")
        if timeout <= 0 or not 1 <= max_response_bytes <= 10_000_000:
            raise ContractError("invalid API timeout or response limit")
        parsed = urllib.parse.urlsplit(endpoint)
        if (
            parsed.scheme != "https"
            or parsed.hostname not in API_HOSTS[key]
            or parsed.username
            or parsed.password
        ):
            raise ContractError("API endpoint is not an allowlisted official HTTPS host")
        config = self.configuration["adapters"][key]
        credential_name = config.get("credential_env")
        credential = os.environ.get(credential_name or "")
        if not credential:
            raise ContractError(f"adapter authentication is unavailable: {key}")
        headers = {"Content-Type": "application/json"}
        if key == "xai":
            headers["Authorization"] = f"Bearer {credential}"
        else:
            headers["x-goog-api-key"] = credential
        request = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        opener = urllib.request.build_opener(_NoRedirect)
        try:
            with opener.open(request, timeout=timeout) as response:
                body = response.read(max_response_bytes + 1)
                if len(body) > max_response_bytes:
                    raise ContractError("API response exceeded the configured limit")
                result = json.loads(body.decode("utf-8"))
        except (urllib.error.URLError, UnicodeError, json.JSONDecodeError) as exc:
            raise ContractError(f"API transport returned an invalid result: {type(exc).__name__}") from exc
        if not isinstance(result, dict):
            raise ContractError("API result root must be an object")
        return result

    def manual_handoff(self, key: str, brief: str, owner_approval: bool = False) -> dict[str, Any]:
        if key != "antigravity":
            raise ContractError("manual handoff is reserved for the Antigravity bridge")
        if not owner_approval:
            raise ContractError("manual handoff requires Owner approval")
        if not brief.strip():
            raise ContractError("manual handoff requires a self-contained brief")
        return {
            "adapter": key,
            "mode": "manual",
            "brief": brief,
            "resume": "record project/conversation identity or use a delta brief",
            "external_action_performed": False,
        }


def load_adapter_config(path: str | Path | None) -> dict[str, Any]:
    if path is None:
        return {"adapters": {key: {"enabled": False} for key in SPECS}}
    with Path(path).open(encoding="utf-8") as handle:
        value = json.load(handle)
    return value
