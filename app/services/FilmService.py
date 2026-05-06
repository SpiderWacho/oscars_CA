from app.domain.entities.film import Film
from app.domain.repositories.film_repository import FilmRepository

FIRST_OSCAR = 1928
LAST_OSCAR = 2024

class FilmService:
    def __init__(self, repository: FilmRepository):
        self.repository = repository

    def get_film(self, film_id: int) -> Film:
        if (film_id <= 0):
            raise ValueError("Invalid ID")
        
        query_result = self.repository.get_by_id(film_id)
        if (query_result is None):
            raise ValueError("Movie doesn't exists in Database")
        return query_result
    
    def get_by_year(self, year: int) -> list[Film]:
        if (year < FIRST_OSCAR or year > LAST_OSCAR):
            raise ValueError("Invalid year")
        return self.repository.get_by_year(year)

    def get_by_title(self, title: str) -> list[Film]:
        return self.repository.get_by_title(title)        
         