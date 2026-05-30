import os


def check_file_exists(path,logger):
    if os.path.exists(path):
        logger.info(f"File found : {path}")
        return True
    else:
        logger.error(f"file not found : {path}")
        return False