"""
Secwexen Arsenal - Configuration Management.

Provides centralized application settings, YAML configuration loading,
environment variable overrides, and logging initialization.
"""

import os
import logging
import logging.config

from pathlib import Path
from typing import Any

import yaml


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = Path(__file__).resolve().parent

CONFIG_FILE = CONFIG_DIR / "config.yaml"
LOGGING_FILE = CONFIG_DIR / "logging.yaml"


class ConfigurationError(Exception):
    """Raised when configuration loading fails."""


def load_yaml(path: Path) -> dict[str, Any]:
    """Load and validate a YAML configuration file."""

    if not path.exists():
        raise ConfigurationError(
            f"Configuration file not found: {path}"
        )

    try:
        with path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

        if not isinstance(data, dict):
            raise ConfigurationError(
                f"Invalid configuration format: {path}"
            )

        return data

    except yaml.YAMLError as exc:
        raise ConfigurationError(
            f"Invalid YAML syntax in {path}: {exc}"
        ) from exc


def load_config() -> dict[str, Any]:
    """Load application configuration."""

    config = load_yaml(CONFIG_FILE)

    # Environment overrides
    environment = os.getenv("SECWEXEN_ENV")

    if environment:
        config.setdefault("app", {})
        config["app"]["environment"] = environment

    debug = os.getenv("SECWEXEN_DEBUG")

    if debug is not None:
        config.setdefault("app", {})
        config["app"]["debug"] = debug.lower() in {
            "1", "true", "yes", "on"
        }

    return config


def load_logging_config() -> None:
    """Initialize centralized logging."""

    logging_config = load_yaml(LOGGING_FILE)

    log_directory = BASE_DIR / "logs"
    log_directory.mkdir(parents=True, exist_ok=True)

    logging.config.dictConfig(logging_config)


def get_logger(name: str) -> logging.Logger:
    """Return a named application logger."""

    return logging.getLogger(name)


# Load application settings
SETTINGS: dict[str, Any] = load_config()


def get_setting(key: str, default: Any = None) -> Any:
    """Retrieve a configuration value using a dotted key."""
    current: Any = SETTINGS

    for part in key.split("."):
        if not isinstance(current, dict):
            return default

        current = current.get(part)

        if current is None:
            return default

    return current
