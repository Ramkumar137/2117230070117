from pydantic import BaseModel

class Service(BaseModel):
    vehicle_id: int
    date: str
    description: str