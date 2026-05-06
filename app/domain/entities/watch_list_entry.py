from pydantic import BaseModel
from enum import Enum
from datetime import datetime

class WatchStatus(Enum):
    PENDING = "pending"
    WATCHED = "watched"
    WANT_TO_WATCH = "want_to_watch"

class WatchlistEntry (BaseModel):
    id: int | None = None
    film_id : int
    user_id : int
    rating: int | None = None
    added_date: datetime
    note: str | None = None
    status: WatchStatus = WatchStatus.PENDING