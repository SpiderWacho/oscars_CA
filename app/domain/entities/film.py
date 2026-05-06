from pydantic import BaseModel

class Film (BaseModel):
    id: int | None = None
    title: str
    year: int
    
