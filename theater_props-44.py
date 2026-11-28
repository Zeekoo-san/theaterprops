# === Stage 44: Журнал действий ===
# Project: TheaterProps
import logging
from datetime import datetime


def configure_logger(name: str, level: int = logging.INFO,
                     log_file: str | None = None) -> logging.Logger:
    """Configure and return a logger for TheaterProps.

    Args:
        name: Logger name, e.g. 'theater_props'.
        level: Numeric logging level (DEBUG, INFO, WARNING, ERROR).
        log_file: Optional path to write records to.

    Returns:
        A configured logging.Logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    formatter = logging.Formatter(
        fmt=(
            '%(asctime)s [%(levelname)-8s] %(name)s: %(message)s'
        ),
        datefmt='%Y-%m-%d %H:%M:%S',
    )

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    if log_file:
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


class ActionLog:
    """Convenience wrapper around logging for issuing action records."""

    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger

    def info(self, message: str) -> None:
        self.logger.info(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def error(self, message: str) -> None:
        self.logger.error(message)
