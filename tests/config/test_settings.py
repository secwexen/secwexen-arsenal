"""Tests for Secwexen Arsenal configuration management."""

from pathlib import Path

import pytest

from config import settings
from config.settings import (
    ConfigurationError,
    load_yaml,
    get_setting,
)


def test_load_yaml_success(tmp_path: Path) -> None:
    """Test successful YAML loading."""
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        "app:\n  name: Secwexen Arsenal\n",
        encoding="utf-8",
    )

    result = load_yaml(config_file)

    assert result["app"]["name"] == "Secwexen Arsenal"


def test_load_yaml_file_not_found() -> None:
    """Test missing configuration file."""
    with pytest.raises(ConfigurationError):
        load_yaml(Path("missing.yaml"))


def test_load_yaml_invalid_syntax(tmp_path: Path) -> None:
    """Test invalid YAML syntax."""
    config_file = tmp_path / "invalid.yaml"
    config_file.write_text("app: [invalid", encoding="utf-8")

    with pytest.raises(ConfigurationError):
        load_yaml(config_file)


def test_load_yaml_invalid_format(tmp_path: Path) -> None:
    """Test invalid YAML data format."""
    config_file = tmp_path / "invalid.yaml"
    config_file.write_text("- item1\n- item2", encoding="utf-8")

    with pytest.raises(ConfigurationError):
        load_yaml(config_file)


def test_get_setting_existing_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test retrieving an existing setting."""
    monkeypatch.setattr(
        settings,
        "SETTINGS",
        {"app": {"name": "Secwexen Arsenal"}},
    )

    assert get_setting("app.name") == "Secwexen Arsenal"


def test_get_setting_missing_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test default value for missing setting."""
    monkeypatch.setattr(settings, "SETTINGS", {})

    assert get_setting("app.name", "default") == "default"


def test_get_setting_nested_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test retrieving nested settings."""
    monkeypatch.setattr(
        settings,
        "SETTINGS",
        {"security": {"network": {"timeout": 30}}},
    )

    assert get_setting("security.network.timeout") == 30


def test_get_setting_none_value(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test handling None configuration values."""
    monkeypatch.setattr(
        settings,
        "SETTINGS",
        {"app": {"name": None}},
    )

    assert get_setting("app.name", "default") == "default"
