from app.domain.entities.person import Person
from app.domain.repositories.person_repository import PersonRepository

class PersonService:
    def __init__(self, repository: PersonRepository):
        self.repository = repository

    def get_person(self, person_id: int) -> Person:
        if (person_id <= 0):
            raise ValueError("Invalid id")
        
        query_result = self.repository.get_by_id(person_id)
        if (query_result is None):
            raise ValueError("Person not found")
        
        return query_result
    
    def search_person_by_name(self, name: str) -> list[Person]:
        return self.repository.search_by_name(name)