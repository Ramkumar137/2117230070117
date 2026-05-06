from fastapi import APIRouter
from models.vehicle import Vehicle
from services.vehicle_service import add_vehicle, get_vehicles
from utils.logging_middleware import Log

router = APIRouter()

@router.post("/vehicles")
def create_vehicle(vehicle: Vehicle):
    Log("backend", "info", "controller", "Creating vehicle")
    return add_vehicle(vehicle)

@router.get("/vehicles")
def list_vehicles():
    Log("backend", "info", "controller", "Fetching vehicles")
    return get_vehicles()