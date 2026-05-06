from pydantic import BaseModel

class Nomination (BaseModel):
    id: int | None = None
    year: int
    category_id: int
    film_id: int
    person_id: int | None = None
    won: bool
