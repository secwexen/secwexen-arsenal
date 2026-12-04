"""Analyze security logs and detect potentially suspicious activity."""

import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import TypedDict


class LogEntry(TypedDict):
    """Define the structure of a parsed log entry."""

    level: str
    timestamp: str
    message: str


class LogAnalysisResult(TypedDict):
    """Define the structure of log analysis results."""

    file: str
    total_lines: int
    parsed_entries: int
    malformed_lines: int
    level_counts: dict[str, int]
    suspicious_count: int
    suspicious_entries: list[LogEntry]


LOG_PATTERN = re.compile(
    r"^\[(?P<level>[A-Z]+)\]\s+"
    r"\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]\s+"
    r"(?P<message>.*)$"
)

DEFAULT_SUSPICIOUS_KEYWORDS = (
    "failed login",
    "authentication failed",
    "unauthorized",
    "access denied",
    "blocked",
    "malware",
    "suspicious",
)


def parse_log_line(line: str) -> LogEntry | None:
    """Parse a single log line.

    Return None if the line does not match the expected log format.
    """
    match = LOG_PATTERN.match(line.strip())

    if not match:
        return None

    entry = match.groupdict()

    try:
        datetime.strptime(entry["timestamp"], "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

    return {
        "level": entry["level"],
        "timestamp": entry["timestamp"],
        "message": entry["message"],
    }


def analyze_log_file(
    log_path: str | Path,
    suspicious_keywords: tuple[str, ...] = DEFAULT_SUSPICIOUS_KEYWORDS,
) -> LogAnalysisResult:
    """Analyze a log file and return a summary of its contents."""
    path = Path(log_path)

    level_counts: Counter[str] = Counter()
    suspicious_entries: list[LogEntry] = []
    total_lines = 0
    parsed_entries = 0
    malformed_lines = 0

    keywords = tuple(
        keyword.casefold()
        for keyword in suspicious_keywords
        if keyword.strip()
    )

    with path.open("r", encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            total_lines += 1

            if not line.strip():
                continue

            entry = parse_log_line(line)

            if entry is None:
                malformed_lines += 1
                continue

            parsed_entries += 1
            level_counts[entry["level"]] += 1

            message = entry["message"].casefold()

            if any(keyword in message for keyword in keywords):
                suspicious_entries.append(entry)

    return {
        "file": str(path),
        "total_lines": total_lines,
        "parsed_entries": parsed_entries,
        "malformed_lines": malformed_lines,
        "level_counts": dict(level_counts),
        "suspicious_count": len(suspicious_entries),
        "suspicious_entries": suspicious_entries,
    }
