from fastapi import APIRouter
from models.service import Service
from services.service_service import schedule_service, get_services
from utils.logging_middleware import Log

router = APIRouter()

@router.post("/services")
def create_service(service: Service):
    Log("backend", "info", "controller", "Scheduling service")
    return schedule_service(service)

@router.get("/services/{vehicle_id}")
def list_services(vehicle_id: int):
    Log("backend", "info", "controller", "Fetching services")
    return get_services(vehicle_id)