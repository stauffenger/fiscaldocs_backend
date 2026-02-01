import json
import logging
import logging.handlers
from pythonjsonlogger import json as jsonlogger
from logging.config import dictConfig

from app.core.enums import LogStatus

def setup_logging():
    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "color": {  # For console output (ANSI)
                "format": "[%(asctime)s] [%(levelname)s] %(message)s",
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
            "json": {  # For file output
                "()": "pythonjsonlogger.json.JsonFormatter",
                "fmt": "%(asctime)s %(levelname)s %(message)s",
            }
        },
        "handlers": {
            "console": {
                "formatter": "color",
                "class": "logging.StreamHandler",
            },
            "file": {
                "formatter": "json",
                "class": "logging.handlers.RotatingFileHandler",
                "filename": "app.log",
                "mode": "a",
                "maxBytes": 1048576,   # 1 MB before rotating
                "backupCount": 10       # keep last 10 logs: app.log.1 → app.log.10
            }
        },
        "loggers": {
            "fiscaldocs_backend": {
                "handlers": ["console", "file"],
                "level": "DEBUG",
                "propagate": False
            }
        },
        "root": {
            "level": "WARNING",
            "handlers": ["console", "file"]
        },
    }

    dictConfig(logging_config)

logger = logging.getLogger("fiscaldocs_backend")
level_map = {
    LogStatus.WARNING: logger.warning,
    LogStatus.ERROR: logger.error,
    LogStatus.ACTION: logger.info,
    LogStatus.REQUEST: logger.info,
    LogStatus.DEFAULT: logger.info,
}

def log_event(title: str, message: str | dict, status: LogStatus = LogStatus.DEFAULT):
    formatted_message = f"[{title}] " + (json.dumps(message) if isinstance(message, dict) else str(message))

    structured = {
        "title": title,
        "status": status.name,
    }

    log_func = level_map.get(status, logger.info)
    log_func(formatted_message, extra=structured)
