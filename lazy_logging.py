import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Rune:
    def __str__(self) -> str:
        print("Returning string for class ...")
        return "Rune"

# Returning string for class ...
# Returning string for class ...
# INFO:__main__:Hi Rune from info

logger.debug("Hi %s from debug", Rune())
logger.info("Hi %s from info", Rune())

# Returning string for class ...
# INFO:__main__:Hi Rune from info

# In summary, using f-strings and .format() causes eager evaluation
# which can result in some overhead for logging. Instead we should use
# the %-option to format our strings.
