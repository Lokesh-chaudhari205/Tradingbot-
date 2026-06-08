import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

def setup_logging(log_file_name="trading_bot.log", level=logging.INFO):
    logger = logging.getLogger()
    logger.setLevel(level)
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")

    file_path = os.path.join(LOG_DIR, log_file_name)
    handler = RotatingFileHandler(file_path, maxBytes=5_000_000, backupCount=3)
    handler.setFormatter(fmt)
    logger.addHandler(handler)

    # also log to console
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    return logger
