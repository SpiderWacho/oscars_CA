from abc import ABC, abstractmethod
from app.domain.entities.nomination import Nomination

class Nomination_Repository(ABC):

    @abstractmethod
    def get_by_id(self, nomination_id: int) -> Nomination | None:
        ...

    @abstractmethod
    def get_winners(self, 
                    year: int | None = None,
                    category_id: int | None = None,
                    ) -> list[Nomination]:
        ...

    @abstractmethod
    def get_by_film_id(self, film_id: int) -> list[Nomination]:
        ...

    @abstractmethod
    def get_by_person_id(self, person_id: int) -> list[Nomination]:
        ...
    