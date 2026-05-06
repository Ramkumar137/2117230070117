# Backend Design – Vehicle Maintenance Scheduler

## Overview

This project is a backend system built using FastAPI. It manages vehicles and their service schedules, while also integrating a logging system to track important backend activities.

The main goal was to design a clean and simple backend with proper structure and logging.

## Tech Stack

- Python
- FastAPI
- Uvicorn

## Project Structure

The project is organized into different layers to keep the code clean and maintainable:

- routes/
- services/
- models/
- utils/
- main.py

## How It Works

1. The client sends a request (using Postman or browser)
2. The request hits the FastAPI route
3. The route calls the service layer
4. The service processes the logic (store/retrieve data)
5. A log is created for the operation
6. Response is sent back to the client

---

## Logging System

A custom logging function is used to send logs to an external logging API.

Each log contains:
- stack
- level
- package
- message

## API Endpoints

### Vehicles
- POST /vehicles
- GET /vehicles

### Services
- POST /services
- GET /services/{vehicle_id}