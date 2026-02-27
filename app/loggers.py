import logging

def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="time=%(asctime)s level=%(levelname)s module=%(name)s msg=%(message)s"
    )
    
    return logging.getLogger('sample_log')

def file_log():
    
    logger = logging.getLogger("api_timing")
    logger.setLevel(logging.INFO)
    
    handler = logging.FileHandler("log/apitime.log")
    formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    logger.propagate = False  
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    return logger