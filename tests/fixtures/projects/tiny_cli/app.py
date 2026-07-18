"""Tiny deterministic CLI fixture."""


def normalize(value: str) -> dict[str, str]:
    return {"value": value.strip(), "status": "ok"}
