from logger import logging

def add(a, b):
    logging.debug("We are inside addition function")
    return a + b

logging.info("Addition function is being called")
print(add(10,12))