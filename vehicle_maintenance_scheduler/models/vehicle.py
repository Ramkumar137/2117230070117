from pydantic import BaseModel

class Vehicle(BaseModel):
    id: int
    name: str
    model: str