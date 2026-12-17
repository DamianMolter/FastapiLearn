from fastapi.testclient import TestClient
from fastapi import status
from ..main import app

client = TestClient(app)

def test_return_health_status():
    response = client.get("/healthy")
    assert response.status_code == status.HTTP_200_OK