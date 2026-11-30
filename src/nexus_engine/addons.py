"""Validation helpers for declarative add-on manifests."""
import json
from pathlib import Path

REQUIRED = {"id", "name", "version", "engine_api", "description", "permissions"}
ALLOWED_PERMISSIONS = {
    "device.read",
    "diagnostics.read",
    "ui.extension",
    "profiles.read",
}


class ManifestError(ValueError):
    pass


def load_manifest(path: str | Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ManifestError(str(exc)) from exc

    if not isinstance(data, dict):
        raise ManifestError("Manifest root must be a JSON object")

    missing = REQUIRED - data.keys()
    if missing:
        raise ManifestError(f"Missing required fields: {', '.join(sorted(missing))}")

    for key in ("id", "name", "version", "engine_api", "description"):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ManifestError(f"'{key}' must be a non-empty string")

    permissions = data["permissions"]
    if not isinstance(permissions, list) or not all(isinstance(p, str) for p in permissions):
        raise ManifestError("'permissions' must be an array of strings")

    unknown = set(permissions) - ALLOWED_PERMISSIONS
    if unknown:
        raise ManifestError(f"Unknown permissions: {', '.join(sorted(unknown))}")

    if len(permissions) != len(set(permissions)):
        raise ManifestError("Duplicate permissions are not allowed")

    return data
