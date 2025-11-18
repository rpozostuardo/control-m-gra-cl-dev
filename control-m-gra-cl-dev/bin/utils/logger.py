import logging
import os
from logging.handlers import TimedRotatingFileHandler

def get_logger(log_dir: str = "logs", level: str = "INFO") -> logging.Logger:
    """
    Retorna un logger configurado para el proceso dado.
    :param log_dir: Carpeta donde guardar los logs del proceso batch
    :param level: Nivel de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    :return: logger configurado
    """
    log_file = os.path.join(f"{log_dir}.log")

    logger = logging.getLogger(log_file)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))  # <--- cambio

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] [%(name)s] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        handler = TimedRotatingFileHandler(
            log_file, when="midnight", backupCount=7, encoding="utf-8"
        )
        handler.setFormatter(formatter)

        console = logging.StreamHandler()
        console.setFormatter(formatter)

        logger.addHandler(handler)
        logger.addHandler(console)

    return logger