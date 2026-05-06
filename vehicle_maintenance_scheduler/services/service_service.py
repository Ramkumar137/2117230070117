services = []

def schedule_service(service):
    services.append(service)
    return service

def get_services(vehicle_id):
    return [s for s in services if s.vehicle_id == vehicle_id]