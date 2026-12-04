"""Tests for the security log analyzer."""

from pathlib import Path

from tools.analysis.python.log_analyzer import (
    analyze_log_file,
    parse_log_line,
)


def test_parse_valid_log_line() -> None:
    """Test parsing a valid log entry."""
    line = "[INFO] [2026-12-05 10:30:00] System started"

    result = parse_log_line(line)

    assert result is not None
    assert result["level"] == "INFO"
    assert result["timestamp"] == "2026-12-05 10:30:00"
    assert result["message"] == "System started"


def test_parse_invalid_log_line() -> None:
    """Test that invalid log entries are rejected."""
    result = parse_log_line("Invalid log entry")

    assert result is None


def test_parse_invalid_timestamp() -> None:
    """Test that invalid timestamps are rejected."""
    line = "[INFO] [2026-99-99 10:30:00] Invalid timestamp"

    assert parse_log_line(line) is None


def test_analyze_log_file(tmp_path: Path) -> None:
    """Test log analysis and suspicious activity detection."""
    log_file = tmp_path / "test.log"

    log_file.write_text(
        "[INFO] [2026-12-05 10:00:00] System started\n"
        "[ERROR] [2026-12-05 10:01:00] Authentication failed\n"
        "[WARNING] [2026-12-05 10:02:00] Access denied\n"
        "Invalid log entry\n",
        encoding="utf-8",
    )

    result = analyze_log_file(log_file)

    assert result["total_lines"] == 4
    assert result["parsed_entries"] == 3
    assert result["malformed_lines"] == 1
    assert result["level_counts"]["INFO"] == 1
    assert result["level_counts"]["ERROR"] == 1
    assert result["level_counts"]["WARNING"] == 1
    assert result["suspicious_count"] == 2


def test_analyze_empty_log_file(tmp_path: Path) -> None:
    """Test analysis of an empty log file."""
    log_file = tmp_path / "empty.log"
    log_file.write_text("", encoding="utf-8")

    result = analyze_log_file(log_file)

    assert result["total_lines"] == 0
    assert result["parsed_entries"] == 0
    assert result["malformed_lines"] == 0
    assert result["suspicious_count"] == 0


def test_custom_suspicious_keywords(tmp_path: Path) -> None:
    """Test analysis with custom suspicious keywords."""
    log_file = tmp_path / "custom.log"

    log_file.write_text(
        "[INFO] [2026-12-05 10:00:00] Firewall alert detected\n",
        encoding="utf-8",
    )

    result = analyze_log_file(
        log_file,
        suspicious_keywords=("firewall alert",),
    )

    assert result["suspicious_count"] == 1
