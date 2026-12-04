"""Tests for the Secwexen Arsenal logging utilities."""

from collections.abc import Callable

import pytest

from utils.logger import (
    LOG_FILE,
    log_error,
    log_info,
    log_warning,
)


@pytest.mark.parametrize(
    ("log_function", "level"),
    [
        (log_info, "INFO"),
        (log_warning, "WARNING"),
        (log_error, "ERROR"),
    ],
)
def test_log_functions_write_to_file_and_console(
    log_function: Callable[[str], None],
    level: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Test that logging functions write to console and log file."""
    message = f"Test {level} message"

    log_function(message)

    # Check console output.
    captured = capsys.readouterr()
    assert f"[{level}]" in captured.out
    assert message in captured.out

    # Check log file output.
    assert LOG_FILE.exists()

    log_content = LOG_FILE.read_text(encoding="utf-8")
    assert f"[{level}]" in log_content
    assert message in log_content


def test_log_directory_exists() -> None:
    """Test that the log directory exists."""
    assert LOG_FILE.parent.exists()
    assert LOG_FILE.parent.is_dir()


def test_log_file_path() -> None:
    """Test that the configured log file has the expected name."""
    assert LOG_FILE.name == "secwexen_arsenal.log"
