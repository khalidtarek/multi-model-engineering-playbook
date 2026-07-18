"""Small path-boundary fixture."""

from pathlib import PurePosixPath
from urllib.parse import unquote


def safe_download_path(root: str, requested: str) -> str:
    decoded = unquote(requested)
    relative = PurePosixPath(decoded)
    if relative.is_absolute() or ".." in relative.parts:
        raise PermissionError("path escapes download root")
    return str(PurePosixPath(root) / relative)
