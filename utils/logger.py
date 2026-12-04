"""Provide timestamped logging utilities for the Secwexen Arsenal project."""

from datetime import datetime
from pathlib import Path
import logging
from logging.handlers import RotatingFileHandler

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "secwexen_arsenal.log"

# Automatically create log directory
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Configure logger
_logger = logging.getLogger("SecwexenArsenal")
_logger.setLevel(logging.DEBUG)
_logger.propagate = False

if not _logger.handlers:
    handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "[%(levelname)s] [%(asctime)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    handler.setFormatter(formatter)
    _logger.addHandler(handler)


def _timestamp() -> str:
    """Return the current local date and time as a formatted string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_info(message: str) -> None:
    """Print and save an informational message."""
    print(f"[INFO] [{_timestamp()}] {message}")
    _logger.info(message)


def log_warning(message: str) -> None:
    """Print and save a warning message."""
    print(f"[WARNING] [{_timestamp()}] {message}")
    _logger.warning(message)


def log_error(message: str) -> None:
    """Print and save an error message."""
    print(f"[ERROR] [{_timestamp()}] {message}")
    _logger.error(message)


if __name__ == "__main__":
    log_info("Secwexen Arsenal logger initialized.")
    log_warning("Logger warning test.")
    log_error("Logger error test.")

    print(f"\n[+] Log directory: {LOG_DIR}")
    print(f"[+] Log file: {LOG_FILE}")
