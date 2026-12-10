import os

from utilities.logger import logger

def test_logging():

    logger.debug("This is a debug message")

    logger.info("Browser opened successfully")
  
    logger.warning("This is a warning message")

    logger.error("This is a error message")

    logger.critical("This is a critical message")

    assert True

print("Current folder:", os.getcwd())
print("Log file location:", os.path.abspath("automation.log"))