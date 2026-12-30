from fastapi.testclient import TestClient
from app import app

# TestClient lets us simulate HTTP requests to our FastAPI app without spinning up a live server
client = TestClient(app)

def test_health_check():
    """Verify the root health check endpoint returns 200 OK."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "travel-booking-api"}

def test_get_flights():
    """Verify the flights endpoint returns a non-empty list of flights."""
    response = client.get("/api/v1/flights")
    assert response.status_code == 200
    data = response.json()
    assert "flights" in data
    assert len(data["flights"]) > 0

def test_get_hotels():
    """Verify the hotels endpoint returns a non-empty list of hotels."""
    response = client.get("/api/v1/hotels")
    assert response.status_code == 200
    data = response.json()
    assert "hotels" in data
    assert len(data["hotels"]) > 0
