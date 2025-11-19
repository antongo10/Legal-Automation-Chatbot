import logging
from loguru import logger


def configure_logging():
    # Bridge loguru with standard logging
    class InterceptHandler(logging.Handler):
        def emit(self, record):
            try:
                level = logger.level(record.levelname).name
            except ValueError:
                level = record.levelno
            logger.log(level, record.getMessage())

    logging.basicConfig(handlers=[InterceptHandler()], level=logging.INFO)
    logger.add("app.log", rotation="1 week", level="INFO")
    logger.info("Logging configured")