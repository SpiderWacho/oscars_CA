from abc import ABC, abstractmethod
from app.domain.entities.watch_list_entry import WatchlistEntry


class WatchListEntryRepository(ABC):

    @abstractmethod
    def get_by_id(self, entry_id: int) -> WatchlistEntry | None:
        ...

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[WatchlistEntry]:
        ...

    @abstractmethod
    def get_by_user_and_film(self, user_id: int, film_id: int) -> WatchlistEntry | None:
        ...

    @abstractmethod
    def save(self, entry: WatchlistEntry) -> WatchlistEntry:
        ...

    @abstractmethod
    def delete(self, entry_id: int) -> None:
        ...