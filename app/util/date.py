from datetime import datetime

from pytz import timezone # type: ignore


def get_now() -> datetime:
    return datetime.now(tz=timezone("UTC"))
