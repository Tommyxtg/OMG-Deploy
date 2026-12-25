import pytz
from datetime import datetime
from logging import getLogger, FileHandler, StreamHandler, INFO, ERROR, basicConfig, Formatter

Formatter.converter = lambda *args: datetime.now(pytz.timezone("Asia/Kolkata")).timetuple()

basicConfig(
    format="[%(asctime)s] [%(levelname)s] - %(message)s",
    datefmt="%d-%b-%y %I:%M:%S %p",
    handlers=[FileHandler("log.txt"), StreamHandler()],
    level=INFO,
)

getLogger("pyrogram").setLevel(ERROR)
LOGGER = getLogger(__name__)
