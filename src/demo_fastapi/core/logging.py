import logging

from demo_fastapi.constants.app import LOG_FORMAT
from demo_fastapi.core.config import LOG_LEVEL


def setup_logging() -> None:
    logging.basicConfig(level=LOG_LEVEL, format=LOG_FORMAT)
