from fastapi import FastAPI
import random

app = FastAPI(
    title="SkyTravel Booking API", 
    description="Backend services for the travel booking platform"
)

# Mock Data
FLIGHTS = [
    {"id": 1, "origin": "Paris", "destination": "New York", "price": 450},
    {"id": 2, "origin": "London", "destination": "Tokyo", "price": 750},
    {"id": 3, "origin": "Marrakesh", "destination": "Rome", "price": 120}
]

HOTELS = [
    {"id": 1, "name": "Grand Plaza Hotel", "city": "New York", "rate_per_night": 200},
    {"id": 2, "name": "Shibuya Oasis", "city": "Tokyo", "rate_per_night": 150},
    {"id": 3, "name": "Atlas Atlas Resort", "city": "Marrakesh", "rate_per_night": 90}
]

@app.get("/")
def read_root():
    """Health check endpoint for Kubernetes liveness/readiness probes."""
    return {"status": "healthy", "service": "travel-booking-api"}

@app.get("/api/v1/flights")
def get_flights():
    """Returns a list of available flights."""
    return {"flights": FLIGHTS}

@app.get("/api/v1/hotels")
def get_hotels():
    """Returns a list of available hotels."""
    return {"hotels": HOTELS}
