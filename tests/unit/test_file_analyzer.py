"""Tests for the file analyzer."""

import hashlib
from pathlib import Path

import pytest

from tools.analysis.python.file_analyzer import (
    analyze_file,
    calculate_sha256,
)


def test_calculate_sha256(tmp_path: Path) -> None:
    """Test SHA-256 hash calculation."""
    file_path = tmp_path / "sample.txt"
    content = b"Secwexen Arsenal"

    file_path.write_bytes(content)

    expected_hash = hashlib.sha256(content).hexdigest()

    assert calculate_sha256(file_path) == expected_hash


def test_analyze_file(tmp_path: Path) -> None:
    """Test file metadata analysis."""
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Secwexen Arsenal", encoding="utf-8")

    result = analyze_file(file_path)

    assert result["name"] == "sample.txt"
    assert result["extension"] == ".txt"
    assert result["size_bytes"] > 0
    assert len(result["sha256"]) == 64
    assert result["is_empty"] is False


def test_analyze_empty_file(tmp_path: Path) -> None:
    """Test analysis of an empty file."""
    file_path = tmp_path / "empty.txt"
    file_path.write_bytes(b"")

    result = analyze_file(file_path)

    assert result["size_bytes"] == 0
    assert result["is_empty"] is True


def test_analyze_missing_file(tmp_path: Path) -> None:
    """Test handling of a nonexistent file."""
    file_path = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        analyze_file(file_path)


def test_sha256_consistency(tmp_path: Path) -> None:
    """Test that identical files produce identical hashes."""
    first_file = tmp_path / "first.txt"
    second_file = tmp_path / "second.txt"

    first_file.write_bytes(b"Same content")
    second_file.write_bytes(b"Same content")

    assert calculate_sha256(first_file) == calculate_sha256(second_file)
