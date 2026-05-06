from abc import ABC, abstractmethod
from app.domain.entities.film import Film

class FilmRepository(ABC):

    @abstractmethod
    def get_by_id(self, film_id: int) -> Film | None:
        ...
    
    @abstractmethod
    def get_by_title(self, title: str) -> list[Film]:
        ...
    
    @abstractmethod
    def get_by_year(self, year: int) -> list[Film]:
        ...