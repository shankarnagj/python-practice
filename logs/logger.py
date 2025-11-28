import logging

logging.basicConfig(level=logging.DEBUG,
 filename="app.log",
 filemode="w",
 format="%(asctime)s - %(levelname)s - %(message)s", 
 datefmt="%d-%m-%Y %H:%M:%S", force=True)
