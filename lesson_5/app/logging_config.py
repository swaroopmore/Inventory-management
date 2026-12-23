import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Create a logs directory
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Define the log file path
LOG_FILE = LOG_DIR / "app.log"


def setup_logging():

    # Get the main application logger
    logger = logging.getLogger("app")

    # Set the minimum logging level
    logger.setLevel(logging.INFO)

    # Prevent duplicate log messages
    logger.propagate = False

    # Avoid adding handlers repeatedly
    if logger.handlers:
        return

    # Define log message format
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # File handler with automatic rotation
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # Attach handlers to the application logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)