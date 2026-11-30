import json
import pytest

from nexus_engine.addons import ManifestError, load_manifest


def test_valid_manifest(tmp_path):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps({
        "id": "org.example.addon",
        "name": "Example",
        "version": "1.0.0",
        "engine_api": "0.1",
        "description": "Test",
        "permissions": ["device.read"],
    }), encoding="utf-8")
    assert load_manifest(path)["name"] == "Example"


def test_unknown_permission_rejected(tmp_path):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps({
        "id": "org.example.addon",
        "name": "Example",
        "version": "1.0.0",
        "engine_api": "0.1",
        "description": "Test",
        "permissions": ["root.shell"],
    }), encoding="utf-8")
    with pytest.raises(ManifestError):
        load_manifest(path)


def test_missing_field_rejected(tmp_path):
    path = tmp_path / "manifest.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ManifestError):
        load_manifest(path)
