"""Service layer for repository exploration fixture."""

from domain import normalize_status


def job_view(record):
    return {"id": record["id"], "status": normalize_status(record["status"])}
