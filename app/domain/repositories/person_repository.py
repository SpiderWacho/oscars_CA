from abc import ABC, abstractmethod
from app.domain.entities.person import Person

class PersonRepository(ABC):
    @abstractmethod
    def get_by_id(self, person_id: int) -> Person | None:
        ...
    
    @abstractmethod
    def search_by_name(self, name: str) -> list[Person]:
        ...