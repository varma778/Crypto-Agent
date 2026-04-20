import logging

try:
    from hermes_agent import Agent as HermesAgent
except ImportError:
    class HermesAgent:
        pass


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


class Agent(HermesAgent):
    """Base agent with shared logger."""

    def __init__(self):
        self.logger = get_logger(self.__class__.__name__)
