
import pytest
from app.main import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_home_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to Jenkins CI/CD Pipeline Project!" in response.data

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_info_endpoint(client):
    response = client.get("/api/info")
    assert response.status_code == 200
    assert response.json["application"] == "Jenkins CI/CD Demo"
