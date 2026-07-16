import logging


def logger():
    logging.basicConfig(
        filename=("expense_log.log"),
        level=logging.INFO,
        format="%(asctime)s - [%(levelname)s] - %(message)s",
        datefmt="%Y-%m-%d %H-%M-%S",
    )
    return logging.getLogger("experse_log")


tracker = logger()
