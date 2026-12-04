"""Analyze file metadata and calculate cryptographic hashes."""

import hashlib
from pathlib import Path
from typing import TypedDict


class FileAnalysisResult(TypedDict):
    """Define the structure of file analysis results."""

    name: str
    path: str
    extension: str
    size_bytes: int
    sha256: str
    is_empty: bool


def calculate_sha256(file_path: str | Path) -> str:
    """Calculate the SHA-256 hash of a file."""
    path = Path(file_path)
    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def analyze_file(file_path: str | Path) -> FileAnalysisResult:
    """Return basic metadata and SHA-256 information for a file."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    file_size = path.stat().st_size

    return {
        "name": path.name,
        "path": str(path.resolve()),
        "extension": path.suffix.lower(),
        "size_bytes": file_size,
        "sha256": calculate_sha256(path),
        "is_empty": file_size == 0,
    }
