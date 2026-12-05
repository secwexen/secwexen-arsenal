"""Tests for Secwexen Arsenal logging configuration."""

import logging
from pathlib import Path

import pytest

from config import settings
from config.settings import get_logger


def test_get_logger_returns_logger() -> None:
    """Test logger creation."""
    logger = get_logger("secwexen.test")

    assert isinstance(logger, logging.Logger)


def test_get_logger_name() -> None:
    """Test logger name."""
    logger = get_logger("secwexen.test")

    assert logger.name == "secwexen.test"


def test_get_logger_same_instance() -> None:
    """Test logger instance consistency."""
    logger1 = get_logger("secwexen.test")
    logger2 = get_logger("secwexen.test")

    assert logger1 is logger2


def test_load_logging_config(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test logging configuration initialization."""
    logging_file = tmp_path / "logging.yaml"

    logging_file.write_text(
        """
version: 1
disable_existing_loggers: false
handlers:
  console:
    class: logging.StreamHandler
    level: INFO
    formatter: simple
    stream: ext://sys.stdout
formatters:
  simple:
    format: "%(levelname)s - %(message)s"
root:
  level: INFO
  handlers: [console]
""",
        encoding="utf-8",
    )

    monkeypatch.setattr(settings, "LOGGING_FILE", logging_file)

    settings.load_logging_config()

    assert logging.getLogger().level == logging.INFO
