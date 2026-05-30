import logging
import os
from config.config import Config

def  get_logger(name = __name__):

    logger = logging.getLogger(name)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        logger.propagate =  False

        log_dir = os.path.dirname(Config.LOG_FILE)

        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        formatter = logging.Formatter(
            "%(asctime)s -%(levelname)s -%(name)s -%(message)s "
        )

        file_handler = logging.FileHandler(Config.LOG_FILE)
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
    

