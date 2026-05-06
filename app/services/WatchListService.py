from app.domain.repositories.watchlist_entry_repository import WatchListEntryRepository
from app.domain.entities.watch_list_entry import WatchlistEntry

class AlreadyExists(Exception):
    pass

class EntryNotFound(Exception):
    pass

class WatchListService: 
    def __init__(self, repository: WatchListEntryRepository):
        self.repository = repository
    
    def add_entry(self, entry: WatchlistEntry) -> WatchlistEntry:
        if self.repository.get_by_user_and_film(entry.user_id, entry.film_id):
            raise AlreadyExists("The entry is already on the watchlist")
        return self.repository.save(entry)
    
    def remove_entry(self, entry: WatchlistEntry) -> None:
        if (not self.repository.get_by_id(entry.id)):
            raise ValueError("No entry found")
        self.repository.delete(entry.id)

    def get_user_watchlist(self, user_id: int) -> list[WatchlistEntry]:
        if user_id is None: 
            raise ValueError("No user found")
        return  self.repository.get_by_user_id(user_id)
    
    def update_entry(self, entry: WatchlistEntry) -> WatchlistEntry:
        return self.repository.save(entry)
        