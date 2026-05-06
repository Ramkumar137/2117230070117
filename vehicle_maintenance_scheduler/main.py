from fastapi import FastAPI
from routes.vehicle_routes import router as vehicle_router
from routes.service_routes import router as service_router

app = FastAPI()

app.include_router(vehicle_router)
app.include_router(service_router)

@app.get("/")
def root():
    return {"message": "Backend running!"}