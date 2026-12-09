"""Logging setup: console plus a file in logs/."""

from __future__ import annotations

import logging

from framework.config import ROOT

LOG_DIR = ROOT / "logs"
LOG_FORMAT = "%(asctime)s %(levelname)-7s %(name)s - %(message)s"


def setup_logging(level: str = "INFO") -> None:
    LOG_DIR.mkdir(exist_ok=True)
    root = logging.getLogger()
    root.setLevel(level)
    if root.handlers:
        return
    for handler in (logging.StreamHandler(), logging.FileHandler(LOG_DIR / "test-run.log")):
        handler.setFormatter(logging.Formatter(LOG_FORMAT))
        root.addHandler(handler)
    # Selenium and urllib3 are very noisy at DEBUG level.
    for noisy in ("selenium", "urllib3", "werkzeug"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
