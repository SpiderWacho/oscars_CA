from pydantic import BaseModel  

class User (BaseModel):
    id: int | None = None
    email: str
    username: str
    password_hash: str